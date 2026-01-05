import logging
from collections import namedtuple
from difflib import get_close_matches

import tidalapi

from connectors.connector import Connector
from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger
from tidify_dataclasses.tidify_dataclasses import Track, Playlist

setup_logger(log_level=GLOBAL_LOGLEVEL)
logger = logging.getLogger(__name__)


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

        logger.info(f"Tidal - Logged in as: {self.session.user.username}")

    def get_playlists(
        self,
    ) -> dict:
        playlist_data = {}
        playlists = self.session.user.playlists()

        if playlists:
            for idx, playlist in enumerate(playlists):
                tracks = playlist.tracks()
                if tracks:
                    playlist_data[playlist.name] = [
                        Track(
                            name=track.name,
                            artist=track.artist.name,
                            album=track.album.name
                            ) for track in tracks
                    ]
                else:
                    logger.warning(
                        f"Playlist {playlist.name} is empty or tracks can not be found"
                    )

        else:
            logger.warning("No playlists found")

        logger.info(f"{len(playlist_data.keys())} Playlists found")

        return playlist_data

    def get_favourite(self) -> None:
        raise NotImplementedError

    def find_track(self, track: Track) -> dict:
        searched_track = {}
        search_results = self.session.search(track.name.lower())

        for result in search_results["tracks"]:
            result_artists = [artist.name for artist in result.artists]

            close_matches = get_close_matches(
                track.artist, result_artists, n=3, cutoff=0.6
            )

            logging.debug(f"close matches found: {close_matches}")

            if len(close_matches) == 1:
                searched_track = result
                return searched_track
            elif len(close_matches) > 1:
                print("multiple artists found", result_artists)
                raise NotImplementedError
            else:
                # continue if no results are found in current search entry
                continue

        logging.info(f"{track.name} not found")
        return None

    def create_playlist(self, name: str, tracks: list, description: str = "") -> None:
        playlist = self.session.user.create_playlist(name, description)
        track_ids = []

        for track in tracks:
            result = self.find_track(track)
            if result:
                track_ids.append(result.id)
        
        playlist.add(track_ids)

        logging.info(f"Playlist {playlist.name} with {len(track_ids)} tracks created")
