import logging
from collections import namedtuple
from difflib import get_close_matches
from typing import List

import spotipy
from spotipy.oauth2 import SpotifyOAuth

from connectors.connector import Connector
from utilities.setup_logger import setup_logger
from tidify_dataclasses import UserData, Artist, Album, Track, Playlist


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
        scope = (
            "playlist-read-private playlist-read-collaborative playlist-modify-private"
        )
        self.session = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
        logger.info(f"Logged in as: {self.session.current_user()["display_name"]}")

    def get_user_data(self) -> UserData:
        return UserData()


    def get_playlists(
        self,
    ) -> dict:
        playlist_data = {}
        playlists = self.session.current_user_playlists()

        if playlists["items"]:
            for idx, playlist in enumerate(playlists["items"]):
                tracks = self.session.playlist_tracks(playlist["id"])
                playlist_tracks = self.get_tracks_from_playlist(tracks)
                playlist_data[playlist["name"]] = playlist_tracks
        else:
            logger.warning("No playlists found")

        return playlist_data

    def get_tracks_from_playlist(self, tracks: list) -> List[namedtuple]:
        tracks_from_playlist = []
        track_data = namedtuple("Track", "name, artist")

        if tracks["items"]:
            tracks_from_playlist = [
                track_data(item["track"]["name"], item["track"]["artists"][0]["name"])
                for item in tracks["items"]
            ]
        else:
            logger.warning(
                "Playlist {playlist.name} is empty or tracks can not be found"
            )
        return tracks_from_playlist

    def find_track(self, track: namedtuple) -> dict:
        searched_track = {}
        search_results = self.session.search(track.name)

        for result in search_results["tracks"]["items"]:
            number_of_artists = len(result["artists"])
            result_artists = [artist["name"] for artist in result["artists"]]

            close_matches = get_close_matches(
                track.artist, result_artists, n=3, cutoff=0.6
            )

            if len(close_matches) == 1:
                searched_track = result
                break
            elif len(close_matches) > 1:
                print("multiple artists found", result_artists)
                raise NotImplementedError
            else:
                print("add logging for not found and remeber what track not found")

        return searched_track

    def create_playlist(
        self, playlist_name: str, track_list: list, public_visibilty: bool = False
    ) -> None:
        # TODO search for name first if exists before creating list / or update existing list
        # propose input to create new one, add copy or merge/ update
        new_playlist = self.session.user_playlist_create(
            user=self.session.current_user()["id"],
            name=playlist_name,
            public=public_visibilty,
        )
        self.session.playlist_add_items(new_playlist["id"], track_list)
