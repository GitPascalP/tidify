from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import UserData, Artist, Album, Track, Playlist
from .serializers import (
    UserDataSerializer,
    ArtistSerializer,
    AlbumSerializer,
    TrackSerializer,
    PlaylistSerializer,
    SelectedPlaylistsSerializer,
)


class UserDataViewSet(viewsets.ModelViewSet):
    queryset = UserData.objects.all()
    serializer_class = UserDataSerializer


class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer


class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer


class TrackViewSet(viewsets.ModelViewSet):
    queryset = Track.objects.all()
    serializer_class = TrackSerializer


class PlaylistViewSet(viewsets.ModelViewSet):
    queryset = Playlist.objects.all()
    serializer_class = PlaylistSerializer


class SelectedPlaylistsView(APIView):
    """Endpoint for handling selected playlists from the frontend."""

    def post(self, request):
        print("Received payload for selected playlists:", request.data)
        playlist_ids = request.data.get("playlistIds", [])
        print("Playlist IDs:", playlist_ids)

        # optionally act on the ids, e.g. fetch models or trigger business logic
        return Response({"received": playlist_ids}, status=status.HTTP_200_OK)

# class ProcessAlbumsView(APIView):

#     def post(self, request):
#         print("Received data:", request.data)

#         album_ids = request.data.get("albumIds", [])

#         print("Album IDs:", album_ids)

#         processed = []

#         for album_id in album_ids:
#             processed.append({
#                 "id": album_id,
#                 "name": f"Album {album_id}",
#                 "message": "Processed successfully"
#             })

#         return Response({"processed": processed}, status=status.HTTP_200_OK)