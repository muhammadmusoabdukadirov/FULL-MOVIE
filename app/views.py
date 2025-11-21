from rest_framework import viewsets, permissions
from .models import (
    User, Genre, Actor, Movie, Comment,
    Rating, Like, UsefulFun, SavedMovie, Tag
)
from .serializers import (
    UserSerializer, GenreSerializer, ActorSerializer, MovieSerializer,
    CommentSerializer, RatingSerializer, LikeSerializer, UsefulFunSerializer,
    SavedMovieSerializer, TagSerializer
)
from rest_framework.permissions import AllowAny

from django.http import HttpResponse
from .permissions import IsAdminOrReadOnly
from rest_framework.generics import ListCreateAPIView


def home(request):
    return HttpResponse("Assalomu Alaykum")


class MovieListCreateView(ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAdminOrReadOnly]


# -------------------------
# USER VIEWSET
# -------------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# -------------------------
# GENRE VIEWSET
# -------------------------
class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# -------------------------
# ACTOR VIEWSET
# -------------------------
class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# -------------------------
# MOVIE VIEWSET
# -------------------------
class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    # permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    permission_classes = [AllowAny]

# -------------------------
# COMMENT VIEWSET
# -------------------------
class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)  # commentni yozgan user ni avtomatik qo'shadi


# -------------------------
# RATING VIEWSET
# -------------------------
class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# -------------------------
# LIKE VIEWSET
# -------------------------
class LikeViewSet(viewsets.ModelViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# -------------------------
# USEFUL/FUN VIEWSET
# -------------------------
class UsefulFunViewSet(viewsets.ModelViewSet):
    queryset = UsefulFun.objects.all()
    serializer_class = UsefulFunSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# -------------------------
# SAVED MOVIE VIEWSET
# -------------------------
class SavedMovieViewSet(viewsets.ModelViewSet):
    queryset = SavedMovie.objects.all()
    serializer_class = SavedMovieSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# -------------------------
# TAG VIEWSET
# -------------------------
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
