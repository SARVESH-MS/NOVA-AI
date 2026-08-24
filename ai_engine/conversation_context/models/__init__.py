from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class ContextMessage: role:str;content:str;created_at:str
