from fastapi.testclient import TestClient
from app.main import app
def test_tools_api():
 with TestClient(app) as c:
  assert c.post('/api/v1/tools/list').status_code==200
  assert c.post('/api/v1/tools/execute/calculator',json={'parameters':{'expression':'1+2'}}).json()['data']['result']==3
