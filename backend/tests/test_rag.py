from fastapi.testclient import TestClient
from app.main import app
class S:
 enabled=True
 def documents(self):return []
 def add_document(self,*x):return type('D',(),{'id':'d','filename':'a.txt','content_type':'text/plain','chunk_count':1})()
 def delete(self,x):return True
 def search(self,q):return []
def test_rag_status_and_document_list():
 with TestClient(app) as c:
  app.state.rag_service=S();assert c.get('/api/v1/rag/status').json()['enabled'];assert c.get('/api/v1/rag/documents').json()==[]
