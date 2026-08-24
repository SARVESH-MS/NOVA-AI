class ContextManager:
 def __init__(self,store,retriever,enabled=True):self._store,self._retriever,self.enabled=store,retriever,enabled
 def create(self,title='New conversation'):return self._store.create(title)
 def list(self):return self._store.list()
 def messages(self,id):return self._store.messages(id)
 def add(self,id,role,content):self._store.add(id,role,content)
 def retrieve(self,id,query):return self._retriever.retrieve(id,query) if self.enabled else []
 def clear(self,id):self._store.clear(id)
 def delete(self,id):return self._store.delete(id)
 def clear_all(self):self._store.clear_all()
