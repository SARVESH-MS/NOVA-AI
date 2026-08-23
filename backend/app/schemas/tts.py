"""Validated request and response contracts for local speech output."""

from typing import Literal

from pydantic import BaseModel, Field


class TtsRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4_000)


class TtsResponse(BaseModel):
    status: Literal["success"]
    message: str
    audio_generated: Literal[True]
    duration: float
