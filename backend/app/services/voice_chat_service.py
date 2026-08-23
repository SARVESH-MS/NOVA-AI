"""Text-only bridge between local speech recognition and local AI chat."""

from __future__ import annotations

import logging

from ai_engine.orchestration.models import ChatResult
from ai_engine.speech_to_text.models import TranscriptionResult

logger = logging.getLogger(__name__)


class VoiceChatService:
    """Turns an existing local recording into a persisted, text-only AI reply."""

    def __init__(self, voice_service, chat_orchestrator) -> None:
        self._voice_service = voice_service
        self._chat_orchestrator = chat_orchestrator

    def respond(self, session_id: str, conversation_id: str | None = None) -> tuple[TranscriptionResult, ChatResult]:
        transcription = self._voice_service.transcribe(session_id)
        if not transcription.text:
            logger.info("Voice session %s contained no transcribed speech", session_id)
            return transcription, ChatResult(conversation_id or "", "I did not detect any speech. Please try again.", "")
        response = self._chat_orchestrator.respond(transcription.text, conversation_id)
        logger.info("Voice session %s completed through text-only AI chat", session_id)
        return transcription, response
