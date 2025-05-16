import logging
from collections import namedtuple

import spotipy
from spotipy.oauth2 import SpotifyOAuth

from connectors.connector import Connector
from utilities.setup_logger import setup_logger

setup_logger(log_level="INFO")
logger = logging.getLogger(__name__)


class SpotifyConnector(Connector):
    """ """

    def __init__(
        self,
    ) -> None:
        super().__init__()

    def login(
        self,
    ) -> None:
        scope = "playlist-read-private playlist-read-collaborative"
        self.session = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
        logger.info(f"Logged in as: {self.session.current_user()["display_name"]}")

    def get_playlists(
        self,
    ) -> dict:
        playlist_data = {}
        track_data = namedtuple("Track", "name, artist")
        playlists = self.session.current_user_playlists()

        if playlists["items"]:
            for idx, playlist in enumerate(playlists["items"]):
                tracks = self.session.playlist_tracks(playlist["id"])
                if tracks["items"]:
                    playlist_data[playlist["name"]] = [
                        track_data(
                            item["track"]["name"], item["track"]["artists"][0]["name"]
                        )
                        for item in tracks["items"]
                    ]
                else:
                    logger.warning(
                        "Playlist {playlist.name} is empty or tracks can not be found"
                    )
        else:
            logger.warning("No playlists found")

        return playlist_data
