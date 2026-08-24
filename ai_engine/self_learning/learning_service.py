from ai_engine.self_learning.learning_rules import LearningRules
class LearningService:
 def __init__(self,store,enabled,max_items):self._store,self.enabled,self._max=store,enabled,max_items
 def create(self,feedback_type,input_context,preferred_behavior,confidence=1.0,enabled=True):
  if not self.enabled:raise ValueError('Self-learning is disabled.')
  LearningRules.validate(feedback_type,input_context,preferred_behavior,confidence)
  if len(self._store.list())>=self._max:raise ValueError('Learned preference limit reached.')
  return self._store.create(feedback_type,input_context.strip(),preferred_behavior.strip(),confidence,enabled)
 def get(self,id):return self._store.get(id)
 def list(self):return self._store.list()
 def delete(self,id):return self._store.delete(id)
 def clear(self):self._store.clear()
 def update(self,id,**changes):
  old=self._store.get(id);v={k:changes.get(k) if changes.get(k)is not None else getattr(old,k) for k in ('feedback_type','input_context','preferred_behavior','confidence')};LearningRules.validate(**v);return self._store.update(id,**changes)
