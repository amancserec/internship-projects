# Unit Tests for CI/CD Pipeline App
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import app


@pytest.fixture
def client():
    """Create a test client."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestIndex:
    def test_index_status_code(self, client):
        response = client.get('/')
        assert response.status_code == 200

    def test_index_returns_json(self, client):
        response = client.get('/')
        data = response.get_json()
        assert 'service' in data
        assert data['status'] == 'running'


class TestHealth:
    def test_health_status_code(self, client):
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_returns_healthy(self, client):
        response = client.get('/health')
        data = response.get_json()
        assert data['status'] == 'healthy'


class TestUsers:
    def test_get_users(self, client):
        response = client.get('/api/users')
        assert response.status_code == 200
        data = response.get_json()
        assert 'users' in data
        assert len(data['users']) >= 2

    def test_get_user_by_id(self, client):
        response = client.get('/api/users/1')
        assert response.status_code == 200
        data = response.get_json()
        assert data['name'] == 'Alice'

    def test_get_user_not_found(self, client):
        response = client.get('/api/users/999')
        assert response.status_code == 404

    def test_create_user(self, client):
        response = client.post('/api/users', json={'name': 'Charlie', 'email': 'charlie@test.com'})
        assert response.status_code == 201
        data = response.get_json()
        assert data['name'] == 'Charlie'

    def test_create_user_missing_name(self, client):
        response = client.post('/api/users', json={'email': 'no-name@test.com'})
        assert response.status_code == 400


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
