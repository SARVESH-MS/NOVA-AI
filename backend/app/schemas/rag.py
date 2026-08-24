from pydantic import BaseModel,Field
class RagSearchRequest(BaseModel): query:str=Field(min_length=1,max_length=2000)
class RagDocumentResponse(BaseModel): id:str; filename:str; content_type:str; chunk_count:int
class RagChunkResponse(BaseModel): document_id:str; filename:str; content:str
