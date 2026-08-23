"""Local-only voice capture and speech-to-text endpoints."""

import logging

from fastapi import APIRouter, HTTPException, Request, status

from ai_engine.speech_to_text.models import VoiceSessionError
from app.schemas.voice import StartVoiceRequest, StartVoiceResponse, TranscribeVoiceRequest, TranscribeVoiceResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/voice", tags=["voice"])


@router.post("/start", response_model=StartVoiceResponse, status_code=status.HTTP_201_CREATED)
def start_voice_capture(payload: StartVoiceRequest, request: Request) -> StartVoiceResponse:
    try:
        session = request.app.state.voice_service.start_recording(payload.duration_seconds)
        return StartVoiceResponse(session_id=session.id, status="recording", duration_seconds=session.duration_seconds)
    except VoiceSessionError as error:
        logger.warning("Voice recording request rejected: %s", error)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(error)) from error


@router.post("/transcribe", response_model=TranscribeVoiceResponse)
def transcribe_voice(payload: TranscribeVoiceRequest, request: Request) -> TranscribeVoiceResponse:
    try:
        result = request.app.state.voice_service.transcribe(payload.session_id)
        return TranscribeVoiceResponse(session_id=result.session_id, text=result.text, language=result.language, model=result.model)
    except VoiceSessionError as error:
        logger.warning("Voice transcription request rejected for %s: %s", payload.session_id, error)
        message = str(error)
        code = status.HTTP_404_NOT_FOUND if "not found" in message else status.HTTP_409_CONFLICT
        raise HTTPException(status_code=code, detail=message) from error
