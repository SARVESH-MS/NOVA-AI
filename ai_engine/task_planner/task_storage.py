from uuid import uuid4
from ai_engine.task_planner.models import Task
class TaskStorage:
 def __init__(self,db):self._db=db
 def create(self,title,description,priority,deadline=None):
  id=str(uuid4())
  with self._db.connection() as c:c.execute('INSERT INTO planned_tasks (id,title,description,priority,status,deadline) VALUES (?,?,?,?,?,?)',(id,title,description,priority,'pending',deadline))
  return self.get(id)
 def get(self,id):
  with self._db.connection() as c:r=c.execute('SELECT * FROM planned_tasks WHERE id=?',(id,)).fetchone()
  if not r:raise KeyError(id)
  return Task(r['id'],r['title'],r['description'],r['priority'],r['status'],r['deadline'])
 def list(self):
  with self._db.connection() as c:rows=c.execute("SELECT * FROM planned_tasks ORDER BY CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END, deadline").fetchall()
  return [Task(r['id'],r['title'],r['description'],r['priority'],r['status'],r['deadline']) for r in rows]
 def update(self,id,**v):
  task=self.get(id); values={'title':task.title,'description':task.description,'priority':task.priority,'status':task.status,'deadline':task.deadline,**{k:x for k,x in v.items() if x is not None}}
  with self._db.connection() as c:c.execute('UPDATE planned_tasks SET title=?,description=?,priority=?,status=?,deadline=?,updated_at=CURRENT_TIMESTAMP WHERE id=?',(values['title'],values['description'],values['priority'],values['status'],values['deadline'],id))
  return self.get(id)
 def delete(self,id):
  with self._db.connection() as c:return c.execute('DELETE FROM planned_tasks WHERE id=?',(id,)).rowcount>0
