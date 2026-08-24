class TaskPlannerService:
 def __init__(self,storage,enabled=True):self._storage,self.enabled=storage,enabled
 def create(self,*a,**k):
  if not self.enabled:raise ValueError('Task planner is disabled.')
  return self._storage.create(*a,**k)
 def list(self):return self._storage.list()
 def get(self,id):return self._storage.get(id)
 def update(self,id,**k):return self._storage.update(id,**k)
 def delete(self,id):return self._storage.delete(id)
 def complete(self,id):return self._storage.update(id,status='completed')
 def plan(self,goal):
  parts=[p.strip() for p in goal.replace('.',',').split(',') if p.strip()]
  return [{'order':i+1,'title':p,'priority':'high' if i==0 else 'medium'} for i,p in enumerate(parts or [goal])]
