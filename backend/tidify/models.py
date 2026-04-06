from django.db import models


class UserData(models.Model):
    name = models.CharField(max_length=200, default="")
    cover = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name


class Artist(models.Model):
    name = models.CharField(max_length=200, default="")
    cover = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.name


class Album(models.Model):
    name = models.CharField(max_length=200, default="")
    artist = models.CharField(max_length=200, default="")
    cover = models.URLField(null=True, blank=True)
    num_tracks = models.IntegerField(default=0)
    genre = models.CharField(max_length=100, default="")

    def __str__(self):
        return self.name


class Track(models.Model):
    name = models.CharField(max_length=200, default="")
    artist = models.CharField(max_length=200, default="")
    album = models.CharField(max_length=200, default="")
    genre = models.CharField(max_length=100, default="")

    def __str__(self):
        return self.name


class Playlist(models.Model):
    name = models.CharField(max_length=200, default="")
    num_tracks = models.IntegerField(default=0)
    tracks = models.ManyToManyField(Track, blank=True)

    def __str__(self):
        return self.name
