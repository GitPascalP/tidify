import logging

from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger
from tidify_dataclasses import UserData, Artist, Album, Track, Playlist

setup_logger(log_level=GLOBAL_LOGLEVEL)
logger = logging.getLogger(__name__)


class Connector:
    """ """

    def __init__(
        self,
    ) -> None:
        self.session: object = None
        self.user_data = UserData()

    def login(
        self,
    ) -> None:
        raise NotImplementedError

    def get_user_data(
        self,
    ) -> None:
        raise NotImplementedError

    def get_artist_data(
        self,
    ) -> None:
        raise NotImplementedError

    def get_album_data(
        self,
    ) -> None:
        raise NotImplementedError

    def get_track_data(
        self,
    ) -> None:
        raise NotImplementedError

    def get_playlist_data(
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

    def find_track(
        self,
    ) -> None:
        raise NotImplementedError

    def create_playlist(
        self,
    ) -> None:
        raise NotImplementedError
