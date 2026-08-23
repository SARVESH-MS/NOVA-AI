import math
class SemanticRetriever:
    def __init__(self, store, engine, limit): self._store,self._engine,self._limit=store,engine,limit
    def retrieve(self, query):
        vector=self._engine.embed(query)
        def score(m): return sum(a*b for a,b in zip(vector,m.embedding))/(math.sqrt(sum(a*a for a in vector))*math.sqrt(sum(b*b for b in m.embedding)) or 1)
        return [m for m in sorted(self._store.list(),key=score,reverse=True) if score(m)>0.25][:self._limit]
