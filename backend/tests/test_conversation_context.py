from fastapi.testclient import TestClient
from app.main import app
class S:
 def create(self,t):return 'c'
 def list(self):return []
 def messages(self,i):return []
 def add(self,*a):pass
 def delete(self,i):return True
 def clear_all(self):pass
def test_context_api():
 with TestClient(app) as c:
  app.state.context_manager=S();assert c.post('/api/v1/conversations',json={'title':'x'}).json()['id']=='c'
