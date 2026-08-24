from pydantic import BaseModel,Field
class TaskCreate(BaseModel):title:str=Field(min_length=1,max_length=200);description:str='';priority:str='medium';deadline:str|None=None
class TaskUpdate(BaseModel):title:str|None=None;description:str|None=None;priority:str|None=None;status:str|None=None;deadline:str|None=None
class TaskView(BaseModel):id:str;title:str;description:str;priority:str;status:str;deadline:str|None
class PlanRequest(BaseModel):goal:str=Field(min_length=1,max_length=2000)
