class MemoryRetriever:
    def __init__(self, store, max_items: int) -> None: self._store, self._max_items = store, max_items
    def retrieve(self, message: str, enabled: bool): return self._store.search(message, self._max_items) if enabled else []
