from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class Memory:
    id: str
    content: str
    category: str
    importance: str
    created_at: datetime
    updated_at: datetime
    last_accessed_at: datetime | None
