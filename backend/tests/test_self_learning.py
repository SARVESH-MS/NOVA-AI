from fastapi.testclient import TestClient
from app.main import app
def test_learning_feedback_api_is_local():
 with TestClient(app) as c:r=c.get('/api/v1/learning/feedback')
 assert r.status_code==200
