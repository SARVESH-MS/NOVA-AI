from fastapi.testclient import TestClient
from app.main import app

def test_preferences_are_available_locally():
    with TestClient(app) as client:
        response = client.get('/api/v1/preferences')
    assert response.status_code == 200
