from django.contrib import admin
from .models import (
    User, Genre, Actor, Movie, Comment, Rating, Like, UsefulFun, SavedMovie, Tag
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_staff', 'theme')
    list_filter = ('is_staff', 'is_superuser', 'theme')
    search_fields = ('username', 'email')


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'dob')
    search_fields = ('first_name', 'last_name')


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_year', 'director', 'country')
    list_filter = ('release_year', 'genre', 'actors')
    search_fields = ('title', 'director')
    filter_horizontal = ('genre', 'actors')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'created_at')
    search_fields = ('user__username', 'movie__title', 'text')
    list_filter = ('created_at',)


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'value')
    search_fields = ('user__username', 'movie__title')
    list_filter = ('value',)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'comment', 'is_like')
    search_fields = ('user__username', 'movie__title', 'comment__text')
    list_filter = ('is_like',)


@admin.register(UsefulFun)
class UsefulFunAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'type')
    list_filter = ('type',)
    search_fields = ('user__username', 'movie__title')


@admin.register(SavedMovie)
class SavedMovieAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'created_at')
    search_fields = ('user__username', 'movie__title')
    list_filter = ('created_at',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    filter_horizontal = ('movies',)
