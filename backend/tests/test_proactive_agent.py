from fastapi.testclient import TestClient

from app.main import app


def test_proactive_status_is_local_and_available():
    with TestClient(app) as client:
        response = client.get("/api/v1/proactive/events/status")
    assert response.status_code == 200
    assert "enabled" in response.json()
