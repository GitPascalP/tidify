import logging
from collections import namedtuple
from difflib import get_close_matches

import tidalapi

from connectors.connector import Connector
from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger
from tidify_dataclasses import UserData, Artist, Album, Track, Playlist

setup_logger(log_level=GLOBAL_LOGLEVEL)
logger = logging.getLogger(__name__)

# TODO:
# fill dataclasses for tidal
# fill dataclasses for spotify
#


class TidalConnector(Connector):
    """ """

    def __init__(
        self,
    ) -> None:
        super().__init__()

    def login(
        self,
    ) -> None:
        self.session = tidalapi.Session()
        self.session.login_oauth_simple()

        self.user_data.id = self.session.user.id
        self.user_data.name = self.session.user.username

        logger.info(f"Logged in as: {self.session.user.username}")

    def get_playlists(
        self,
        limit: int = 1000,
    ) -> dict:
        tidal_playlists = self.session.user.playlists()

        if tidal_playlists:
            for idx, p in enumerate(tidal_playlists):
                extracted_tracks = self.get_playlist_tracks(p.id)
                self.user_data.playlists.append(
                    Playlist(
                        id=p.id,
                        name=p.name,
                        uri="",
                        num_tracks=len(extracted_tracks),
                        tracks=extracted_tracks,
                    )
                )

                if idx > limit:
                    break
        else:
            logger.warning("No playlists found")

        logger.debug(f"{len(self.user_data.playlists)} playlists found")

    def get_playlist_tracks(self, playlist_id: str) -> list:
        tidal_playlist = self.session.playlist(playlist_id)
        playlist_tracks = []

        if tidal_playlist.tracks:
            for t in tidal_playlist.tracks():

                playlist_tracks.append(
                    Track(
                        id=t.id,
                        uri="",
                        name=t.name,
                        artist=t.artist.name,
                        album=t.album.name,
                        playback=t.listen_url,
                        cover="",
                    )
                )
        else:
            logger.warning(
                "Playlist {tidal_playlist.name} is empty or tracks can not be found"
            )

        return playlist_tracks

    def find_track(self, track: Track) -> Track:
        searched_track = {}
        search_results = self.session.search(track.name.lower())

        for result in search_results["tracks"]:
            number_of_artists = len(result.artists)
            result_artists = [artist.name for artist in result.artists]

            close_matches = get_close_matches(
                track.artist, result_artists, n=3, cutoff=0.6
            )

            logging.debug(f"close matches found: {close_matches}")

            if len(close_matches) == 1:
                logging.info(f"Close matches found: {close_matches}")
                return result
            elif len(close_matches) > 1:
                # TODO implement solution for multiple matches
                logging.info("multiple artists found", result_artists)
                raise NotImplementedError
            else:
                logging.warn(f"Track: {track.name} not found on tidal")
                return None

    def create_playlist(self, source_playlist: Playlist) -> None:
        new_tidal_playlist = self.session.user.create_playlist(
            title=source_playlist.name,
            description="",  # TODO read description from source playlist
            public=False,  # TODO read from source playlist
        )

        for track in source_playlist:
            tidal_track = self.find_track(track)
            logging.info(f"Add: {tidal_track.name} to Playlist: {source_playlist.name}")
            new_tidal_playlist.add(tidal_track.id)
