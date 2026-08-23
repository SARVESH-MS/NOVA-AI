"""Validated HTTP contracts for the local voice-to-text API."""

from typing import Literal

from pydantic import BaseModel, Field


class StartVoiceRequest(BaseModel):
    duration_seconds: float = Field(default=5, gt=0, description="Bounded local recording duration.")


class StartVoiceResponse(BaseModel):
    session_id: str
    status: Literal["recording"]
    duration_seconds: float


class TranscribeVoiceRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=64)


class TranscribeVoiceResponse(BaseModel):
    session_id: str
    text: str
    language: str | None
    model: str
    audio_deleted: Literal[True] = True
