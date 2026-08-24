from __future__ import annotations
from uuid import uuid4
from ai_engine.self_learning.models import LearningFeedback
class FeedbackStore:
 def __init__(self,database):self._database=database
 def create(self,feedback_type,input_context,preferred_behavior,confidence=1.0,enabled=True):
  id=str(uuid4())
  with self._database.connection() as c:c.execute('INSERT INTO self_learning_feedback (id,feedback_type,input_context,preferred_behavior,confidence,enabled) VALUES (?,?,?,?,?,?)',(id,feedback_type,input_context,preferred_behavior,confidence,int(enabled)))
  return self.get(id)
 def get(self,id):
  with self._database.connection() as c:r=c.execute('SELECT * FROM self_learning_feedback WHERE id=?',(id,)).fetchone()
  if not r:raise KeyError(id)
  return self._item(r)
 def list(self):
  with self._database.connection() as c:rows=c.execute('SELECT * FROM self_learning_feedback ORDER BY updated_at DESC').fetchall()
  return [self._item(r) for r in rows]
 def update(self,id,**changes):
  old=self.get(id);v={k:getattr(old,k) for k in ('feedback_type','input_context','preferred_behavior','confidence','enabled')};v.update({k:x for k,x in changes.items() if x is not None})
  with self._database.connection() as c:c.execute('UPDATE self_learning_feedback SET feedback_type=?,input_context=?,preferred_behavior=?,confidence=?,enabled=?,updated_at=CURRENT_TIMESTAMP WHERE id=?',(v['feedback_type'],v['input_context'],v['preferred_behavior'],v['confidence'],int(v['enabled']),id))
  return self.get(id)
 def delete(self,id):
  with self._database.connection() as c:return c.execute('DELETE FROM self_learning_feedback WHERE id=?',(id,)).rowcount>0
 def clear(self):
  with self._database.connection() as c:c.execute('DELETE FROM self_learning_feedback')
 @staticmethod
 def _item(r):return LearningFeedback(r['id'],r['feedback_type'],r['input_context'],r['preferred_behavior'],r['confidence'],bool(r['enabled']),r['created_at'],r['updated_at'])
