import json
from uuid import uuid4
from ai_engine.rag.models import Document,KnowledgeChunk
class VectorStore:
 def __init__(self,db):self._db=db
 def add(self,filename,content_type,chunks,embeddings,model):
  did=str(uuid4())
  with self._db.connection() as c:
   c.execute('INSERT INTO rag_documents (id,filename,content_type,chunk_count) VALUES (?,?,?,?)',(did,filename,content_type,len(chunks)))
   for i,(chunk,embedding) in enumerate(zip(chunks,embeddings)):c.execute('INSERT INTO rag_chunks (id,document_id,chunk_index,content,embedding_json,embedding_model) VALUES (?,?,?,?,?,?)',(str(uuid4()),did,i,chunk,json.dumps(embedding),model))
  return Document(did,filename,content_type,len(chunks))
 def documents(self):
  with self._db.connection() as c:rows=c.execute('SELECT * FROM rag_documents ORDER BY created_at DESC').fetchall()
  return [Document(r['id'],r['filename'],r['content_type'],r['chunk_count']) for r in rows]
 def delete(self,id):
  with self._db.connection() as c:return c.execute('DELETE FROM rag_documents WHERE id=?',(id,)).rowcount>0
 def chunks(self):
  with self._db.connection() as c:rows=c.execute('SELECT c.*,d.filename FROM rag_chunks c JOIN rag_documents d ON d.id=c.document_id').fetchall()
  return [KnowledgeChunk(r['id'],r['document_id'],r['filename'],r['content'],json.loads(r['embedding_json'])) for r in rows]
