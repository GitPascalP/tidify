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
            "playlist-read-private playlist-read-collaborative playlist-modify-private playlist-modify-public"
        )
        self.session = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))

        self.user_data.id = self.session.current_user()["id"]
        self.user_data.name = self.session.current_user()["display_name"]

        logger.info(f"Logged in as: {self.session.current_user()["display_name"]}")

    def get_playlists(
        self,
        limit: int = 1000,
    ) -> dict:
        playlists = self.session.current_user_playlists()

        if playlists:
            for idx, p in enumerate(playlists["items"]):
                extracted_tracks = self.get_playlist_tracks(p["id"])
                self.user_data.playlists.append(
                    Playlist(
                        id=p["id"],
                        name=p["name"],
                        uri=p["uri"],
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
        spotify_playlist = self.session.playlist_tracks(playlist_id)
        playlist_tracks = []

        if spotify_playlist:
            for t in spotify_playlist["items"]:
                playlist_tracks.append(
                    Track(
                        id=t["track"]["id"],
                        uri=t["track"]["uri"],
                        name=t["track"]["name"],
                        artist=t["track"]["artists"][0]["name"],
                        album=t["track"]["album"]["name"],
                        playback=t["track"]["id"],
                    )
                )
        else:
            logger.warning(
                "Playlist {playlist.name} is empty or tracks can not be found"
            )
        return playlist_tracks

    def find_track(self, track: Track) -> dict:
        searched_track = {}
        search_results = self.session.search(track.name)

        for result in search_results["tracks"]["items"]:
            number_of_artists = len(result["artists"])
            result_artists = [artist["name"] for artist in result["artists"]]

            close_matches = get_close_matches(
                track.artist, result_artists, n=3, cutoff=0.6
            )

            logging.debug(f"close matches found: {close_matches}")

            if len(close_matches) == 1:
                searched_track = result
                return result
            elif len(close_matches) > 1:
                # TODO implement solution for multiple matches
                print("multiple artists found", result_artists)
                raise NotImplementedError
            else:
                logging.warn(f"Track: {track.name} not found on spotify")
                return None

    def create_playlist(
        self, playlist: Playlist, public_visibilty: bool = False
    ) -> None:
        # TODO search for name first if exists before creating list / or update existing list
        # propose input to create new one, add copy or merge/ update
        new_playlist = self.session.user_playlist_create(
            user=self.session.current_user()["id"],
            name=playlist.name + "_test",
            public=public_visibilty,
        )
        spotify_track_list = [self.find_track(track) for track in playlist.tracks]
        self.session.playlist_add_items(new_playlist["id"], spotify_track_list)
