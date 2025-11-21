from rest_framework import serializers
from .models import (
    User, Genre, Actor, Movie, Comment, 
    Rating, Like, UsefulFun, SavedMovie, Tag
)


# -------------------------
# USER SERIALIZER
# -------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'theme']


# -------------------------
# GENRE SERIALIZER
# -------------------------
class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'description']


# -------------------------
# ACTOR SERIALIZER
# -------------------------
class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'first_name', 'last_name', 'dob']


# -------------------------
# MOVIE SERIALIZER
# -------------------------
class MovieSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(many=True, read_only=True)
    actors = ActorSerializer(many=True, read_only=True)
    tags = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = [
            'id', 'title', 'description', 'release_year', 'duration',
            'genre', 'actors', 'director', 'country', 'trailer_link', 'tags'
        ]


# -------------------------
# COMMENT SERIALIZER
# -------------------------
class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'user', 'movie', 'text', 'created_at']


# -------------------------
# RATING SERIALIZER
# -------------------------
class RatingSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Rating
        fields = ['id', 'user', 'movie', 'value']


# -------------------------
# LIKE SERIALIZER
# -------------------------
class LikeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Like
        fields = ['id', 'user', 'movie', 'comment', 'is_like']


# -------------------------
# USEFUL/FUN SERIALIZER
# -------------------------
class UsefulFunSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UsefulFun
        fields = ['id', 'user', 'movie', 'type']


# -------------------------
# SAVED MOVIE SERIALIZER
# -------------------------
class SavedMovieSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = SavedMovie
        fields = ['id', 'user', 'movie', 'created_at']


# -------------------------
# TAG SERIALIZER
# -------------------------
class TagSerializer(serializers.ModelSerializer):
    movies = MovieSerializer(many=True, read_only=True)

    class Meta:
        model = Tag
        fields = ['id', 'name', 'movies']
