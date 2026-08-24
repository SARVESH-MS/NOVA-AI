from fastapi.testclient import TestClient
from app.main import app
def test_reasoning_status_is_local():
 with TestClient(app) as c:r=c.get('/api/v1/reasoning/status')
 assert r.status_code==200
