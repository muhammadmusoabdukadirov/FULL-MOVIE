from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet, GenreViewSet, ActorViewSet, MovieViewSet,
    CommentViewSet, RatingViewSet, LikeViewSet, UsefulFunViewSet,
    SavedMovieViewSet, TagViewSet
)
from .views import home


router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'genres', GenreViewSet)
router.register(r'actors', ActorViewSet)
router.register(r'movies', MovieViewSet)
router.register(r'comments', CommentViewSet)
router.register(r'ratings', RatingViewSet)
router.register(r'likes', LikeViewSet)
router.register(r'usefulfun', UsefulFunViewSet)
router.register(r'savedmovies', SavedMovieViewSet)
router.register(r'tags', TagViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('', home),
]
