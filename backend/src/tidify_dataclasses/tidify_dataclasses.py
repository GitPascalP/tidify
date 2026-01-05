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

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "artist": self.artist,
            "cover": self.cover,
            "num_tracks": self.num_tracks,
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

@dataclass
class Track:
    name: str = ""
    artist: str = "" #Artist = field(default_factory=Artist)
    album: str = "" #Album = field(default_factory=Album)

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "artist": self.artist,
            "album": self.album,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "artist" in data:
            self.artist = data["artist"]
        if "album" in data:
            self.album = data["album"]

@dataclass
class Playlist:
    name: str = ""
    num_tracks: int = 0

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "num_tracks": self.num_tracks,
        }

    def from_dict(self, data: dict) -> None:
        if "name" in data:
            self.name = data["name"]
        if "num_tracks" in data:
            self.num_tracks = data["num_tracks"]
