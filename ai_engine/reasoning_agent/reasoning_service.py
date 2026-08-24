from ai_engine.reasoning_agent.reasoning_rules import ReasoningRules
class ReasoningService:
 def __init__(self,store,engine,enabled=True):self._store,self._engine,self.enabled=store,engine,enabled
 def query(self,user_query,reasoning_type=None):
  if not self.enabled:return None
  kind=ReasoningRules.select_type(user_query,reasoning_type);sources,summary=self._engine.reason(user_query,kind)
  return self._store.create(user_query,kind,sources,summary)
 def history(self):return self._store.list()
 def delete(self,id):return self._store.delete(id)
 def clear(self):self._store.clear()
