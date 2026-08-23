"""Validated request and response schemas for text-only local chat."""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8_000)
    conversation_id: str | None = Field(default=None, min_length=1, max_length=64)


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    model: str
