from django.contrib import admin
from .models import UserData, Artist, Album, Track, Playlist

admin.site.register(UserData)
admin.site.register(Artist)
admin.site.register(Album)
admin.site.register(Track)
admin.site.register(Playlist)

