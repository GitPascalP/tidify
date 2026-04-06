from rest_framework.routers import DefaultRouter
from django.urls import path

from .views import (
    UserDataViewSet,
    ArtistViewSet,
    AlbumViewSet,
    TrackViewSet,
    PlaylistViewSet,
    SelectedPlaylistsView,
)

router = DefaultRouter()
router.register(r"userdata", UserDataViewSet)
router.register(r"artists", ArtistViewSet)
router.register(r"albums", AlbumViewSet)
router.register(r"tracks", TrackViewSet)
router.register(r"playlists", PlaylistViewSet)
#router.register(r"selectedPlaylists", PlaylistViewSet)

urlpatterns = router.urls

urlpatterns += [
    path("selected-playlists/", SelectedPlaylistsView.as_view()),
]
