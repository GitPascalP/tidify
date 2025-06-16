from dataclasses import dataclass

# TODO have one for both spotidy and tidal ? => spotify id, tidal id

@dataclass
class UserData:
    id: int
    name: str
    cover: str

@dataclass
class Artist:
    id: int
    name: str
    cover: str


class Album:
    id: int
    name: str
    artist: Artist
    cover: str
    num_tracks: int
    playback: str


@dataclass
class Track:
    id: int
    uri: str
    name: str
    artist: Artist
    album: Album
    playback: str
    cover: str  # todo maybe taken from album


@dataclass
class Playlist:
    id: int
    uri: str
    name: str
    num_tracks: int
