from uuid import uuid4
from ai_engine.conversation_context.models import ContextMessage
class ContextStore:
 def __init__(self,db):self._db=db
 def create(self,title='New conversation'):
  id=str(uuid4())
  with self._db.connection() as c:c.execute('INSERT INTO conversations (id,title) VALUES (?,?)',(id,title));c.execute('INSERT INTO conversation_context_metadata (conversation_id) VALUES (?)',(id,))
  return id
 def list(self):
  with self._db.connection() as c:return c.execute('SELECT id,title,updated_at FROM conversations ORDER BY updated_at DESC').fetchall()
 def messages(self,id):
  with self._db.connection() as c:rows=c.execute('SELECT role,content,created_at FROM messages WHERE conversation_id=? ORDER BY created_at,rowid',(id,)).fetchall()
  return [ContextMessage(r['role'],r['content'],r['created_at']) for r in rows]
 def add(self,id,role,content):
  with self._db.connection() as c:c.execute('INSERT INTO messages (id,conversation_id,role,content) VALUES (?,?,?,?)',(str(uuid4()),id,role,content))
 def clear(self,id):
  with self._db.connection() as c:c.execute('DELETE FROM messages WHERE conversation_id=?',(id,));c.execute('UPDATE conversation_context_metadata SET cleared_at=CURRENT_TIMESTAMP WHERE conversation_id=?',(id,))
 def delete(self,id):
  with self._db.connection() as c:return c.execute('DELETE FROM conversations WHERE id=?',(id,)).rowcount>0
 def clear_all(self):
  with self._db.connection() as c:c.execute('DELETE FROM conversations')
