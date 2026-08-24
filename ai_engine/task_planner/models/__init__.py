from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class Task: id:str;title:str;description:str;priority:str;status:str;deadline:str|None
