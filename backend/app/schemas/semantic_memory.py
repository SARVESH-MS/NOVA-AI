from pydantic import BaseModel, Field
class SemanticMemoryCreate(BaseModel): content:str=Field(min_length=1,max_length=1000); category:str='general'; importance:str='medium'
class SemanticMemoryResponse(BaseModel): id:str; content:str; category:str; importance:str
