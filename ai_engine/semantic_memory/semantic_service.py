from ai_engine.memory.memory_service import SENSITIVE,CATEGORIES,IMPORTANCE
class SemanticService:
    def __init__(self,store,engine,enabled,max_items): self._store,self._engine,self.enabled,self._max=store,engine,enabled,max_items
    def create(self,content,category='general',importance='medium'):
        if not self.enabled: raise ValueError('Semantic memory is disabled.')
        if SENSITIVE.search(content): raise ValueError('Sensitive information cannot be stored in memory.')
        if category not in CATEGORIES or importance not in IMPORTANCE: raise ValueError('Invalid memory category or importance.')
        if len(self._store.list())>=self._max: raise ValueError('Memory item limit reached.')
        return self._store.create(content.strip(),category,importance,self._engine.embed(content),self._engine._name)
    def list(self): return self._store.list()
    def delete(self,id): return self._store.delete(id)
    def clear(self): self._store.clear()
