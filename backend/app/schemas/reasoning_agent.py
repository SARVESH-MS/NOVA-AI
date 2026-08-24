from typing import Literal
from pydantic import BaseModel,Field
ReasoningType=Literal['knowledge_summary','task_recommendation','preference_aware_explanation','context_explanation']
class ReasoningQuery(BaseModel):user_query:str=Field(min_length=1,max_length=8000);reasoning_type:ReasoningType|None=None
class ReasoningView(BaseModel):id:str;user_query:str;reasoning_type:str;input_sources:str;reasoning_summary:str;created_at:str|None=None
