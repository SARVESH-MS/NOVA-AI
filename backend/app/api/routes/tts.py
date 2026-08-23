"""Explicit local text-to-speech endpoint; it does not execute any action."""

import logging

from fastapi import APIRouter, HTTPException, Request, status

from ai_engine.text_to_speech.models import TtsError
from app.schemas.tts import TtsRequest, TtsResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/tts", tags=["tts"])


@router.post("/speak", response_model=TtsResponse)
def speak(payload: TtsRequest, request: Request) -> TtsResponse:
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Text cannot be blank.")
    try:
        result = request.app.state.tts_service.speak(text)
    except (TtsError, ValueError) as error:
        logger.warning("Local TTS request rejected: %s", error)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error)) from error
    return TtsResponse(status="success", message="Speech generated", audio_generated=True, duration=result.duration_seconds)
