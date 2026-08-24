class LearningRetriever:
 def __init__(self,store,max_items):self._store,self._max=store,max_items
 def retrieve(self,message,enabled):
  if not enabled:return []
  words={x.lower() for x in message.split() if len(x)>2};items=[x for x in self._store.list() if x.enabled]
  ranked=sorted(items,key=lambda x:sum(w in f'{x.input_context} {x.preferred_behavior}'.lower() for w in words),reverse=True)
  relevant=[x for x in ranked if not words or any(w in f'{x.input_context} {x.preferred_behavior}'.lower() for w in words)]
  return (relevant or items)[:self._max]
