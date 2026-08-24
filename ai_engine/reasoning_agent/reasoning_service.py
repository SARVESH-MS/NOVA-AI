from ai_engine.reasoning_agent.reasoning_rules import ReasoningRules
class ReasoningService:
 def __init__(self,store,engine,enabled=True,max_history_items=500):self._store,self._engine,self.enabled,self._max=store,engine,enabled,max_history_items
 def query(self,user_query,reasoning_type=None):
  if not self.enabled:return None
  kind=ReasoningRules.select_type(user_query,reasoning_type);sources,summary=self._engine.reason(user_query,kind)
  result=self._store.create(user_query,kind,sources,summary);self._store.prune(self._max);return result
 def history(self):return self._store.list()
 def delete(self,id):return self._store.delete(id)
 def clear(self):self._store.clear()
