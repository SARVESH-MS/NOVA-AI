class ContextRetriever:
 def __init__(self,store,max_messages):self._store,self._max=store,max_messages
 def retrieve(self,id,query):
  all_=self._store.messages(id);recent=all_[-self._max:];words={w.lower() for w in query.split() if len(w)>2}
  relevant=[m for m in all_[:-self._max] if words and any(w in m.content.lower() for w in words)]
  return (relevant[-max(0,self._max-len(recent)):]+recent)[-self._max:]
