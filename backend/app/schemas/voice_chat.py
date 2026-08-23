"""Validated contract for the local voice-to-text-to-AI flow."""

from pydantic import BaseModel, Field


class VoiceChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=64)
    conversation_id: str | None = Field(default=None, min_length=1, max_length=64)


class VoiceChatResponse(BaseModel):
    transcription: str
    response: str
    conversation_id: str | None
    speech_model: str
    chat_model: str | None
    audio_deleted: bool = True
