from django.core.management.base import BaseCommand
from tidify.models import UserData, Artist, Album, Track, Playlist


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # Clear existing data
        UserData.objects.all().delete()
        Artist.objects.all().delete()
        Album.objects.all().delete()
        Track.objects.all().delete()
        Playlist.objects.all().delete()

        # Create UserData
        user = UserData.objects.create(
            name="John Doe",
            cover="https://example.com/user.jpg"
        )

        # Create Artists
        beatles = Artist.objects.create(
            name="The Beatles",
            cover="https://example.com/beatles.jpg"
        )
        pinkfloyd = Artist.objects.create(
            name="Pink Floyd",
            cover="https://example.com/pinkfloyd.jpg"
        )

        # Create Albums
        abbey_road = Album.objects.create(
            name="Abbey Road",
            artist="The Beatles",
            cover="https://example.com/abbey_road.jpg",
            num_tracks=17,
            genre="Rock"
        )
        let_it_be = Album.objects.create(
            name="Let It Be",
            artist="The Beatles",
            cover="https://example.com/let_it_be.jpg",
            num_tracks=12,
            genre="Rock"
        )
        dark_side = Album.objects.create(
            name="The Dark Side of the Moon",
            artist="Pink Floyd",
            cover="https://example.com/dark_side.jpg",
            num_tracks=10,
            genre="Progressive Rock"
        )

        # Create Tracks
        track1 = Track.objects.create(
            name="Come Together",
            artist="The Beatles",
            album="Abbey Road",
            genre="Rock"
        )
        track2 = Track.objects.create(
            name="Something",
            artist="The Beatles",
            album="Abbey Road",
            genre="Rock"
        )
        track3 = Track.objects.create(
            name="The Long and Winding Road",
            artist="The Beatles",
            album="Let It Be",
            genre="Rock"
        )
        track4 = Track.objects.create(
            name="Time",
            artist="Pink Floyd",
            album="The Dark Side of the Moon",
            genre="Progressive Rock"
        )
        track5 = Track.objects.create(
            name="Money",
            artist="Pink Floyd",
            album="The Dark Side of the Moon",
            genre="Progressive Rock"
        )

        # Create Playlists
        playlist1 = Playlist.objects.create(
            name="Classic Rock Hits",
            num_tracks=5
        )
        playlist1.tracks.add(track1, track2, track3, track4, track5)

        playlist2 = Playlist.objects.create(
            name="Beatles Collection",
            num_tracks=3
        )
        playlist2.tracks.add(track1, track2, track3)

        self.stdout.write(self.style.SUCCESS("Database seeded successfully"))
