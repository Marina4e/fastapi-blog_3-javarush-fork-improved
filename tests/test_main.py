from fastapi.testclient import TestClient
from app.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_frontend_page_is_served():
    with TestClient(app) as client:
        response = client.get("/frontend/")
    assert response.status_code == 200
    assert "FastAPI Blog" in response.text
