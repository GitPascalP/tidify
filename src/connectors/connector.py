import logging

from utilities.setup_logger import setup_logger

setup_logger(log_level="DEBUG")
logger = logging.getLogger(__name__)


class Connector:
    """ """

    def __init__(
        self,
    ) -> None:
        self.session: object = None
        self.playlists: list = []

    def login(
        self,
    ) -> None:
        raise NotImplementedError

    def get_user_data(
        self,
    ) -> None:
        raise NotImplementedError

    def get_playlists(
        self,
    ) -> None:
        raise NotImplementedError

    def get_tracks_from_playlist(
        self,
    ) -> None:
        raise NotImplementedError
