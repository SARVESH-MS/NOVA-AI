import re

from ai_engine.memory.errors import SensitiveMemoryError

SENSITIVE = re.compile(r"(password|api[_ -]?key|access[_ -]?token|auth(?:entication)?[_ -]?token|private[_ -]?key|secret)\s*[:=]", re.I)
CATEGORIES = {"preference", "personal_context", "project", "instruction", "general"}
IMPORTANCE = {"low", "medium", "high"}

class MemoryService:
    def __init__(self, store, enabled: bool, max_items: int) -> None: self._store, self._enabled, self._max_items = store, enabled, max_items
    @property
    def enabled(self): return self._enabled
    @property
    def store(self): return self._store
    def set_enabled(self, enabled: bool): self._enabled = enabled
    def create(self, content, category="general", importance="medium"):
        if not self._enabled: raise ValueError("Memory is disabled.")
        if SENSITIVE.search(content): raise SensitiveMemoryError("Sensitive information cannot be stored in memory.")
        if category not in CATEGORIES or importance not in IMPORTANCE: raise ValueError("Invalid memory category or importance.")
        if len(self._store.list()) >= self._max_items: raise ValueError("Memory item limit reached.")
        return self._store.create(content.strip(), category, importance)
    def list(self): return self._store.list()
    def delete(self, identifier): return self._store.delete(identifier)
    def clear(self): self._store.clear()
