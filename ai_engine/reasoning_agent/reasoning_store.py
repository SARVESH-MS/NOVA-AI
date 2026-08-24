from uuid import uuid4
from ai_engine.reasoning_agent.models import ReasoningResult
class ReasoningStore:
 def __init__(self,database):self._database=database
 def create(self,user_query,reasoning_type,input_sources,reasoning_summary):
  id=str(uuid4())
  with self._database.connection() as c:c.execute('INSERT INTO reasoning_history (id,user_query,reasoning_type,input_sources,reasoning_summary) VALUES (?,?,?,?,?)',(id,user_query,reasoning_type,input_sources,reasoning_summary))
  return self.get(id)
 def get(self,id):
  with self._database.connection() as c:r=c.execute('SELECT * FROM reasoning_history WHERE id=?',(id,)).fetchone()
  if not r:raise KeyError(id)
  return ReasoningResult(r['id'],r['user_query'],r['reasoning_type'],r['input_sources'],r['reasoning_summary'],r['created_at'])
 def list(self):
  with self._database.connection() as c:rows=c.execute('SELECT * FROM reasoning_history ORDER BY created_at DESC').fetchall()
  return [ReasoningResult(r['id'],r['user_query'],r['reasoning_type'],r['input_sources'],r['reasoning_summary'],r['created_at']) for r in rows]
 def delete(self,id):
  with self._database.connection() as c:return c.execute('DELETE FROM reasoning_history WHERE id=?',(id,)).rowcount>0
 def clear(self):
  with self._database.connection() as c:c.execute('DELETE FROM reasoning_history')
 def prune(self,keep):
  with self._database.connection() as c:c.execute('DELETE FROM reasoning_history WHERE id NOT IN (SELECT id FROM reasoning_history ORDER BY created_at DESC LIMIT ?)',(keep,))
