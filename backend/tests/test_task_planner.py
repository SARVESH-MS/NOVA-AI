from fastapi.testclient import TestClient
from app.main import app
class S:
 def plan(self,g):return [{'order':1,'title':g,'priority':'high'}]
 def list(self):return []
def test_task_plan_api():
 with TestClient(app) as c:
  app.state.task_planner=S();assert c.post('/api/v1/tasks/plan',json={'goal':'Build NOVA'}).json()['plan'][0]['title']=='Build NOVA'
