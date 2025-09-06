from dataclasses import dataclass, field
from typing import Optional, List
from collections import namedtuple


@dataclass
class Artist:
    id: Optional[int] = field(default_factory=lambda: None)
    name: Optional[str] = field(default_factory=lambda: None)
    cover: Optional[str] = field(default_factory=lambda: None)


@dataclass
class Album:
    id: Optional[int] = field(default_factory=lambda: None)
    name: Optional[str] = field(default_factory=lambda: None)
    artist: Optional[Artist] = field(default_factory=lambda: None)
    cover: Optional[str] = field(default_factory=lambda: None)
    num_tracks: Optional[int] = field(default_factory=lambda: None)
    playback: Optional[str] = field(default_factory=lambda: None)


@dataclass
class Track:
    id: Optional[int] = field(default_factory=lambda: None)
    uri: Optional[str] = field(default_factory=lambda: None)
    name: Optional[str] = field(default_factory=lambda: None)
    artist: Optional[Artist] = field(default_factory=lambda: None)
    album: Optional[Album] = field(default_factory=lambda: None)
    playback: Optional[str] = field(default_factory=lambda: None)
    cover: Optional[str] = field(default_factory=lambda: None)


@dataclass
class Playlist:
    id: Optional[int] = field(default_factory=lambda: None)
    uri: Optional[str] = field(default_factory=lambda: None)
    name: Optional[str] = field(default_factory=lambda: None)
    num_tracks: Optional[int] = field(default_factory=lambda: None)
    tracks: List[Track] = field(default_factory=list)


@dataclass
class UserData:
    id: Optional[int] = field(default_factory=lambda: None)
    name: Optional[str] = field(default_factory=lambda: None)
    cover: Optional[str] = field(default_factory=lambda: None)
    playlists: List[Playlist] = field(default_factory=list)
