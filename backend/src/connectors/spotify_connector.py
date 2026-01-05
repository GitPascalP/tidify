import logging
from collections import namedtuple
from difflib import get_close_matches
from typing import List

import spotipy
from spotipy.oauth2 import SpotifyOAuth

from connectors.connector import Connector
from utilities.setup_logger import setup_logger
from tidify_dataclasses.tidify_dataclasses import UserData, Artist, Album, Track, Playlist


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
        logger.info(f"Spotify - Logged in as: {self.session.current_user()["display_name"]}")

    def get_user_data(self) -> UserData:
        # TODO implement and fill user data 
        return UserData()

    def get_album(self, album) -> Album:
        return Album(
            name=album["album"]["name"],
            artist=album["album"]["artists"][0]["name"],
            num_tracks=album["album"]["total_tracks"],
            )
        
    def get_playlists(
        self,
    ) -> dict:
        playlist_data = {}
        playlists = self.session.current_user_playlists()

        if playlists["items"]:
            for idx, playlist in enumerate(playlists["items"]):
                tracks = self.session.playlist_tracks(playlist["id"])
                playlist_data[playlist["name"]] = self.get_tracks_from_playlist(tracks)
        else:
            logger.warning(
                f"Playlist {playlist["name"]} is empty or tracks can not be found"
            )
        return playlist_data

    def get_tracks_from_playlist(self, tracks: list) -> List[namedtuple]:
        if tracks["items"]:
            tracks_from_playlist = [
                Track(
                    name=track["track"]["name"],
                    artist=track["track"]["artists"][0]["name"],
                    album=track["track"]["album"]["name"]
                    ) for track in tracks["items"]
            ]
            return tracks_from_playlist
        else:
            logger.warning(
                "Playlist {playlist.name} is empty or tracks can not be found"
            )
            return []

    def get_favorite_tracks(self, limit: int = 50) -> list:
        favorite_tracks = []
        for offset in range(50):
            tracks = self.session.current_user_saved_tracks(limit=limit, offset=offset*limit)
            tracks_converted = self.get_tracks_from_playlist(tracks)
            favorite_tracks += tracks_converted

            if len(tracks_converted) >= limit:
                # more tracks to read
                continue
            else:
                # all tracks have been read
                break

        logging.debug(f"{len(favorite_tracks)} favorite tracks found")
        return favorite_tracks

    def get_favorite_albums(self, limit: int = 50) -> list:
        favorite_albums = []

        for offset in range(50):
            albums = self.session.current_user_saved_albums(limit=limit, offset=offset*limit)
            albums_converted = [self.get_album(album) for album in albums['items']]
            favorite_albums += albums_converted

            if len(albums_converted) >= limit:
                # more albums to read
                continue
            else:
                # all albums have been read
                break

        logging.debug(f"{len(favorite_albums)} favorite albums found")
        return favorite_albums

    def find_track(self, track: Track) -> dict:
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

        return None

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
