import logging
from difflib import get_close_matches

from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger
from utilities.utils import convert_string

setup_logger(log_level=GLOBAL_LOGLEVEL)
logger = logging.getLogger(__name__)


class UserInterface:
    """ """

    def __init__(self, target_playlist: str, playlists: dict) -> None:
        self.target_playlist = target_playlist
        self.playlist_data = playlists

    def read_user_input(
        self,
    ) -> None:
        pass

    def convert_playlist_keys(
        self,
    ) -> dict:
        return {convert_string(k): v for k, v in self.playlist_data.items()}

    def find_playlist_key(self, target_playlist_name: str) -> str:
        playlist_data_convert = self.convert_playlist_keys(self.playlist_data)
        search_name = convert_string(target_playlist_name)
        close_keys = get_close_matches(
            search_name, playlist_data_convert.keys(), n=5, cutoff=0.5
        )
        return close_keys
