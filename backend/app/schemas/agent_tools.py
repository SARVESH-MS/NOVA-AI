from pydantic import BaseModel,Field
class ToolExecuteRequest(BaseModel): parameters:dict=Field(default_factory=dict)
class ToolResponse(BaseModel): tool_name:str; success:bool; data:dict
