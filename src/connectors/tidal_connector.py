import logging
from collections import namedtuple

import tidalapi

from connectors.connector import Connector
from utilities.setup_logger import setup_logger

setup_logger(log_level="WARNING")
logger = logging.getLogger(__name__)
logging.getLogger("tidalapi").setLevel(logging.WARNING)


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

        return playlist_data
