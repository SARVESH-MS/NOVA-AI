from typing import Literal
from pydantic import BaseModel, Field

class MemoryCreateRequest(BaseModel):
    content: str = Field(min_length=1, max_length=1000)
    category: Literal["preference", "personal_context", "project", "instruction", "general"] = "general"
    importance: Literal["low", "medium", "high"] = "medium"
class MemoryResponse(BaseModel): id: str; content: str; category: str; importance: str
class MemoryStatusResponse(BaseModel): enabled: bool; total_memories: int
class MemoryEnabledRequest(BaseModel): enabled: bool
