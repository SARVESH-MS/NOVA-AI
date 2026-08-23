from fastapi.testclient import TestClient
from app.main import app

def test_memory_api_create_status_delete() -> None:
    with TestClient(app) as client:
        client.delete("/api/v1/memory")
        created = client.post("/api/v1/memory", json={"content":"I prefer Java examples", "category":"preference", "importance":"medium"})
        status = client.get("/api/v1/memory/status")
        client.delete(f"/api/v1/memory/{created.json()['id']}")
    assert created.status_code == 201
    assert status.json()["total_memories"] == 1

def test_memory_rejects_secrets() -> None:
    with TestClient(app) as client:
        response = client.post("/api/v1/memory", json={"content":"password: abc123"})
    assert response.status_code == 422
