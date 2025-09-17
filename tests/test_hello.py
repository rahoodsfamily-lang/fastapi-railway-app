"""
Test module for hello endpoints.
"""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_hello_endpoint():
    """Test the /hello endpoint returns correct message."""
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_hello_detailed_endpoint():
    """Test the /hello/detailed endpoint."""
    response = client.get("/hello/detailed")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Hello World"
    assert data["status"] == "success"
    assert "timestamp" in data


def test_personalized_hello():
    """Test the personalized hello endpoint."""
    response = client.get("/hello/John")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello John!"}


def test_health_endpoint():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "message" in data
    assert "timestamp" in data


def test_root_endpoint():
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data
    assert "status" in data


def test_process_message():
    """Test the message processing endpoint."""
    response = client.post("/hello/process?message=test")
    assert response.status_code == 200
    data = response.json()
    assert data["original_message"] == "test"
    assert data["processed_message"] == "TEST"
    assert data["character_count"] == 4
    assert data["word_count"] == 1
