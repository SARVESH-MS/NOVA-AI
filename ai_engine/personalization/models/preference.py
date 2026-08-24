from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Preference:
    id: str
    category: str
    key: str
    value: str
    source: str
    enabled: bool
    created_at: str | None = None
    updated_at: str | None = None
