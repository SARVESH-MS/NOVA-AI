import math
from ai_engine.rag.errors import RagDisabledError
class RagService:
 def __init__(self,loader,chunker,store,embedding,enabled,max_results):self._loader,self._chunker,self._store,self._embedding,self.enabled,self._max=loader,chunker,store,embedding,enabled,max_results
 def add_document(self,filename,data,content_type):
  if not self.enabled:raise RagDisabledError('Local RAG is disabled.')
  chunks=self._chunker.split(self._loader.load(filename,data))
  if not chunks:raise ValueError('Document contains no extractable text.')
  return self._store.add(filename,content_type,chunks,[self._embedding.embed(c) for c in chunks],self._embedding._name)
 def search(self,query):
  if not self.enabled:return []
  v=self._embedding.embed(query)
  def s(c):return sum(a*b for a,b in zip(v,c.embedding))/(math.sqrt(sum(a*a for a in v))*math.sqrt(sum(b*b for b in c.embedding)) or 1)
  return [c for c in sorted(self._store.chunks(),key=s,reverse=True) if s(c)>0.25][:self._max]
 def documents(self):return self._store.documents()
 def delete(self,id):return self._store.delete(id)
