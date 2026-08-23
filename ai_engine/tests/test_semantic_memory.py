from ai_engine.semantic_memory.semantic_retriever import SemanticRetriever
class E:
 def embed(self,x):return [1,0] if 'java' in x.lower() else [0,1]
class M:
 def __init__(self,c,e):self.content,self.embedding=c,e
class S:
 def list(self):return [M('Java examples',[1,0]),M('Travel plans',[0,1])]
def test_retrieves_related_memory():assert SemanticRetriever(S(),E(),1).retrieve('show Java code')[0].content=='Java examples'
