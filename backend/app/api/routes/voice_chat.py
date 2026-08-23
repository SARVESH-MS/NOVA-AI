"""Local voice conversation endpoint; it returns text and executes nothing."""

import logging

from fastapi import APIRouter, HTTPException, Request, status

from ai_engine.ollama.errors import OllamaModelUnavailableError, OllamaUnavailableError
from ai_engine.speech_to_text.models import VoiceSessionError
from app.schemas.voice_chat import VoiceChatRequest, VoiceChatResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/voice-chat", tags=["voice-chat"])


@router.post("", response_model=VoiceChatResponse)
def voice_chat(payload: VoiceChatRequest, request: Request) -> VoiceChatResponse:
    """Transcribe a completed local recording then pass only text to local chat."""
    try:
        transcription, chat_result = request.app.state.voice_chat_service.respond(
            payload.session_id, payload.conversation_id
        )
    except VoiceSessionError as error:
        logger.warning("Voice-chat session rejected for %s: %s", payload.session_id, error)
        message = str(error)
        code = status.HTTP_404_NOT_FOUND if "not found" in message else status.HTTP_409_CONFLICT
        raise HTTPException(status_code=code, detail=message) from error
    except (OllamaModelUnavailableError, OllamaUnavailableError) as error:
        logger.warning("Local AI unavailable for voice chat: %s", error)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error)) from error

    return VoiceChatResponse(
        transcription=transcription.text,
        response=chat_result.response,
        conversation_id=chat_result.conversation_id or None,
        speech_model=transcription.model,
        chat_model=chat_result.model or None,
    )
