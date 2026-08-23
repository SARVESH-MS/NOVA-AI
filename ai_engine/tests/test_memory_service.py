import sqlite3
from pathlib import Path
from ai_engine.memory import MemoryService, MemoryStore

class Db:
    def __init__(self, path): self.path = path
    def connection(self):
        from contextlib import contextmanager
        @contextmanager
        def cm():
            c=sqlite3.connect(self.path); c.row_factory=sqlite3.Row
            try: yield c; c.commit()
            finally: c.close()
        return cm()

def test_memory_create_retrieve_clear(tmp_path: Path) -> None:
    path=tmp_path/'memory.db'; db=Db(path)
    with db.connection() as c: c.execute("CREATE TABLE memories (id TEXT PRIMARY KEY, user_id TEXT DEFAULT 'local-user', content TEXT, category TEXT, importance TEXT, created_at TEXT, updated_at TEXT, last_accessed_at TEXT)")
    service=MemoryService(MemoryStore(db), True, 2)
    item=service.create("Prefers Java examples", "preference", "medium")
    assert service.list()[0].id == item.id
    service.clear(); assert service.list() == []
