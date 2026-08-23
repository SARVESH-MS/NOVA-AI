from dataclasses import dataclass
@dataclass(frozen=True, slots=True)
class WakeWordStatus:
    enabled: bool; wake_word: str; state: str
