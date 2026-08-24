from typing import Literal
from pydantic import BaseModel,Field
FeedbackType=Literal['response_style','coding_style','explanation_style','language_style']
class FeedbackCreate(BaseModel):
 feedback_type:FeedbackType;input_context:str=Field(default='',max_length=1000);preferred_behavior:str=Field(min_length=1,max_length=2000);confidence:float=Field(default=1,ge=0,le=1);enabled:bool=True
class FeedbackUpdate(BaseModel):
 feedback_type:FeedbackType|None=None;input_context:str|None=Field(default=None,max_length=1000);preferred_behavior:str|None=Field(default=None,min_length=1,max_length=2000);confidence:float|None=Field(default=None,ge=0,le=1);enabled:bool|None=None
class FeedbackView(FeedbackCreate):
 id:str;created_at:str|None=None;updated_at:str|None=None
