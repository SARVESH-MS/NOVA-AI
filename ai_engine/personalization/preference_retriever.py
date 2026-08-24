class PreferenceRetriever:
    def __init__(self, store, max_items: int) -> None:
        self._store, self._max_items = store, max_items

    def retrieve(self, message: str, enabled: bool) -> list:
        if not enabled:
            return []
        words = {word.lower() for word in message.split() if len(word) > 2}
        preferences = [item for item in self._store.list() if item.enabled]
        ranked = sorted(preferences, key=lambda item: sum(word in f"{item.key} {item.value}".lower() for word in words), reverse=True)
        relevant = [item for item in ranked if not words or any(word in f"{item.key} {item.value}".lower() for word in words)]
        return (relevant or preferences)[: self._max_items]
