
class TestPosts:
    URL = "https://jsonplaceholder.typicode.com/"

    def test_get_posts_return_200(self, session):
        response = session.get(f"{self.URL}/posts")
        assert response.status_code == 200

    
    def test_create_post(self, session):
        payload = {
            "title": "foo",
            "body": "bar",
            "userId": 1
        }
        headers = {
            "Content-type": "application/json; charset=UTF-8",
        }
        response = session.post(f"{self.URL}/posts", json=payload, headers=headers)
        assert response.status_code == 201
