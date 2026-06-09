import requests
import pytest

class TestPosts:
    URL = "https://jsonplaceholder.typicode.com/"

    def test_get_posts_return_200(self, session):
        response = session.get(f"{self.URL}/posts")
        assert response.status_code == 200
