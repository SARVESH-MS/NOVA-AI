from pydantic import BaseModel,Field
class ConversationCreate(BaseModel):title:str=Field(default='New conversation',min_length=1,max_length=200)
class ContextMessageCreate(BaseModel):role:str;content:str=Field(min_length=1,max_length=8000)
