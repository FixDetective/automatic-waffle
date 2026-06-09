import pytest

class TestPosts:
    URL = "https://jsonplaceholder.typicode.com/"

    def test_get_all_posts(self, session):
        response = session.get(f"{self.URL}/posts")
        assert response.status_code == 200

    @pytest.mark.parametrize(
            "post_id, status", 
            [
                (9999, 404),    # Несуществующий пост
                (1, 200),
                (20, 200),
                (100, 200),
                ("abc", 404)    # Неверный формат id
            ]
    )
    def test_get_post_by_id(self, session, post_id, status):
        response = session.get(f"{self.URL}/posts/{post_id}")
        assert response.status_code == status
        data = response.json()
        if response.status_code == 200:
            assert all(k in data for k in ("id", "title", "body", "userId"))
            assert data["id"] == post_id


    
    def test_create_post(self, session):
        payload = {"title": "foo", "body": "bar", "userId": 1}
        headers = {
            "Content-type": "application/json; charset=UTF-8",
        }
        response = session.post(f"{self.URL}/posts", json=payload, headers=headers)
        assert response.status_code == 201

    def test_update_post(self, session):
        payload = {"id": 1, "title": "foo", "body": "bar", "userId": 1}
        headers = {
            "Content-type": "application/json; charset=UTF-8",
        }
        response = session.put(f"{self.URL}/posts/1", json=payload, headers=headers)
        assert response.status_code == 200

    def test_delete_post(self, session):
        response = session.delete(f"{self.URL}/posts/1")
        assert response.status_code == 200
