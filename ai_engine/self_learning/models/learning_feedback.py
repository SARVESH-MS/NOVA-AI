from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class LearningFeedback:
 id:str;feedback_type:str;input_context:str;preferred_behavior:str;confidence:float;enabled:bool;created_at:str|None=None;updated_at:str|None=None
