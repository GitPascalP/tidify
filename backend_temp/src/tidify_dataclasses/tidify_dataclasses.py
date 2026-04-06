from dataclasses import dataclass, field
from typing import Optional

@dataclass
class UserData:
    name: str = ""
    cover: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "cover": self.cover,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "cover" in data:
            self.cover = data["cover"]

@dataclass
class Artist:
    name: str = ""
    cover: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "cover": self.cover,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "cover" in data:
            self.cover = data["cover"]

@dataclass
class Album:
    name: str = ""
    artist: str = "" #Artist = field(default_factory=Artist)
    cover: Optional[str] = None
    num_tracks: int = 0
    genre: str = ""

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "artist": self.artist,
            "cover": self.cover,
            "num_tracks": self.num_tracks,
            "genre": self.genre,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "artist" in data:
            self.artist = data["artist"]
        if "cover" in data:
            self.cover = data["cover"]
        if "num_tracks" in data:
            self.num_tracks = data["num_tracks"]
        if "genre" in data:
            self.genre = data["genre"]

@dataclass
class Track:
    name: str = ""
    artist: str = "" #Artist = field(default_factory=Artist)
    album: str = "" #Album = field(default_factory=Album)
    genre: str = ""

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "artist": self.artist,
            "album": self.album,
            "genre": self.genre,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "artist" in data:
            self.artist = data["artist"]
        if "album" in data:
            self.album = data["album"]
        if "genre" in data:
            self.genre = data["genre"]

@dataclass
class Playlist:
    name: str = ""
    num_tracks: int = 0
    tracks: list[Track] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "num_tracks": self.num_tracks,
            "tracks": [track.to_dict() for track in self.tracks],
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "num_tracks" in data:
            self.num_tracks = data["num_tracks"]
        if "tracks" in data:
            self.tracks = [Track(**track_data) if isinstance(track_data, dict) else track_data for track_data in data["tracks"]]
