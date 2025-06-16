import logging
from collections import namedtuple
from difflib import get_close_matches

import tidalapi

from connectors.connector import Connector
from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger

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
        logger.info(f"Logged in as: {self.session.user.username}")

    def get_playlists(
        self,
    ) -> dict:
        playlist_data = {}
        track_data = namedtuple("Track", "name, artist")
        playlists = self.session.user.playlists()

        if playlists:
            for idx, playlist in enumerate(playlists):
                tracks = playlist.tracks()
                if tracks:
                    playlist_data[playlist.name] = [
                        track_data(track.name, track.artist.name) for track in tracks
                    ]
                else:
                    logger.warning(
                        "Playlist {playlist.name} is empty or tracks can not be found"
                    )

        else:
            logger.warning("No playlists found")

        logger.info(f"{len(playlist_data.keys())} Playlists found")

        return playlist_data

    def get_tracks_from_playlist(self) -> None:
        raise NotImplementedError

    def find_track(self, track: namedtuple) -> dict:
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
                searched_track = result
                break
            elif len(close_matches) > 1:
                print("multiple artists found", result_artists)
                raise NotImplementedError
            else:
                print("add logging for not found and remeber what track not found")

        logging.info(f"{searched_track} found")

        return searched_track

    def create_playlist(self) -> None:
        pass
