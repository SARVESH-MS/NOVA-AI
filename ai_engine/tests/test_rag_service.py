from ai_engine.rag.rag_service import RagService
class Loader:
 def load(self,*x):return 'Java linked lists use nodes. Python tuples are unrelated.'
class Chunker:
 def split(self,x):return x.split('. ')[:2]
class E:
 _name='local'
 def embed(self,x):return [1,0] if 'Java' in x else [0,1]
class Store:
 def __init__(self):self.items=[]
 def add(self,*args):self.items=[type('C',(),{'document_id':'d','filename':'a.txt','content':c,'embedding':e})() for c,e in zip(args[2],args[3])];return type('D',(),{'id':'d'})()
 def chunks(self):return self.items
 def documents(self):return []
 def delete(self,x):return True
def test_rag_indexes_and_retrieves_related_text():
 s=RagService(Loader(),Chunker(),Store(),E(),True,1);s.add_document('a.txt',b'x','text/plain');assert 'Java' in s.search('Java examples')[0].content
