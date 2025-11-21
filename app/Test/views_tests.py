from rest_framework.test import APITestCase
from django.urls import reverse
from ..models import Movie

class MovieViewTest(APITestCase):
    def test_get_movie_list(self):
        Movie.objects.create(
            title="Test Movie",
            description="Test Desc",
            release_year=2024,
            duration=100,
            director="Test Director",
            country="USA"
        )

        url = reverse('movie-list') 
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1) 
