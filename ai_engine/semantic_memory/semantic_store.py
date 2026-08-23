import json
from uuid import uuid4
from ai_engine.semantic_memory.models import SemanticMemory
class SemanticStore:
    def __init__(self, database): self._db=database
    def create(self, content, category, importance, embedding, model):
        identifier=str(uuid4())
        with self._db.connection() as c: c.execute("INSERT INTO semantic_memories (id,content,category,importance,embedding_json,embedding_model) VALUES (?,?,?,?,?,?)",(identifier,content,category,importance,json.dumps(embedding),model))
        return SemanticMemory(identifier,content,category,importance,embedding)
    def list(self):
        with self._db.connection() as c: rows=c.execute("SELECT * FROM semantic_memories ORDER BY updated_at DESC").fetchall()
        return [SemanticMemory(r['id'],r['content'],r['category'],r['importance'],json.loads(r['embedding_json'])) for r in rows]
    def delete(self,id):
        with self._db.connection() as c:return c.execute("DELETE FROM semantic_memories WHERE id=?",(id,)).rowcount>0
    def clear(self):
        with self._db.connection() as c:c.execute("DELETE FROM semantic_memories")
