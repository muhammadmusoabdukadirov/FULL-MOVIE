from django.test import TestCase
from ..models import Movie
from ..serializers import MovieSerializer

class MovieSerializerTest(TestCase):
    def test_movie_serializer(self):
        movie = Movie.objects.create(
            title="Test Movie",
            description="Test Desc",
            release_year=2024,
            duration=120,
            director="Test Director",
            country="USA"
        )

        serializer = MovieSerializer(movie)
        data = serializer.data
        
        self.assertEqual(data['title'], "Test Movie")
        self.assertEqual(data['duration'], 120)
