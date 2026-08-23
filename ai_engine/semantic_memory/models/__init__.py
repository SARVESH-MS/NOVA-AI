from dataclasses import dataclass
@dataclass(frozen=True, slots=True)
class SemanticMemory:
    id: str; content: str; category: str; importance: str; embedding: list[float]
