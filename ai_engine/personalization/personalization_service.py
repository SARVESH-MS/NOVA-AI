from ai_engine.personalization.preference_rules import PreferenceRules


class PersonalizationService:
    def __init__(self, store, enabled: bool, max_items: int) -> None:
        self._store, self.enabled, self._max_items = store, enabled, max_items

    def create(self, category, key, value, enabled=True):
        if not self.enabled:
            raise ValueError("Personalization is disabled.")
        PreferenceRules.validate(category, key, value)
        if len(self._store.list()) >= self._max_items:
            raise ValueError("Preference item limit reached.")
        return self._store.create(category, key.strip(), value.strip(), enabled=enabled)

    def get(self, identifier): return self._store.get(identifier)
    def list(self): return self._store.list()
    def delete(self, identifier): return self._store.delete(identifier)
    def clear(self): self._store.clear()

    def update(self, identifier, **changes):
        existing = self._store.get(identifier)
        category = changes.get("category") or existing.category
        key = changes.get("key") or existing.key
        value = changes.get("value") or existing.value
        PreferenceRules.validate(category, key, value)
        return self._store.update(identifier, **changes)
