from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class ReasoningResult:
 id:str;user_query:str;reasoning_type:str;input_sources:str;reasoning_summary:str;created_at:str|None=None
