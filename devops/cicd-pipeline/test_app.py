"""Unit tests for the Flask application."""

import pytest
from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestHomeEndpoint:
    """Tests for the / endpoint."""

    def test_home_returns_200(self, client):
        """Home endpoint should return HTTP 200."""
        response = client.get("/")
        assert response.status_code == 200

    def test_home_returns_json(self, client):
        """Home endpoint should return valid JSON."""
        response = client.get("/")
        data = response.get_json()
        assert data is not None
        assert data["status"] == "healthy"
        assert "version" in data

    def test_home_message(self, client):
        """Home endpoint should include a welcome message."""
        response = client.get("/")
        data = response.get_json()
        assert "message" in data


class TestApiDataEndpoint:
    """Tests for the /api/data endpoint."""

    def test_api_data_returns_200(self, client):
        """API data endpoint should return HTTP 200."""
        response = client.get("/api/data")
        assert response.status_code == 200

    def test_api_data_returns_list(self, client):
        """API data endpoint should return a list of data."""
        response = client.get("/api/data")
        data = response.get_json()
        assert "data" in data
        assert isinstance(data["data"], list)

    def test_api_data_source(self, client):
        """API data endpoint should include source field."""
        response = client.get("/api/data")
        data = response.get_json()
        assert data["source"] == "flask-app"


class TestHealthzEndpoint:
    """Tests for the /healthz endpoint."""

    def test_healthz_returns_200(self, client):
        """Healthz endpoint should return HTTP 200."""
        response = client.get("/healthz")
        assert response.status_code == 200

    def test_healthz_returns_ok(self, client):
        """Healthz endpoint should return status ok."""
        response = client.get("/healthz")
        data = response.get_json()
        assert data["status"] == "ok"
