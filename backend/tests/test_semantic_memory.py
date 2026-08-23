from fastapi.testclient import TestClient
from app.main import app
class Service:
 enabled=True
 def create(self,*x):
  from types import SimpleNamespace
  return SimpleNamespace(id='x',content=x[0],category=x[1],importance=x[2])
 def list(self):return []
 def delete(self,x):return True
 def clear(self):pass
def test_semantic_api_mocked():
 with TestClient(app) as c:
  app.state.semantic_memory_service=Service()
  r=c.post('/api/v1/semantic-memory',json={'content':'I prefer Java'})
 assert r.status_code==200
