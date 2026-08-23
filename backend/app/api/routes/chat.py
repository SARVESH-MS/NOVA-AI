"""Text-only local chat endpoint; no tools or computer actions are available."""

import logging

from fastapi import APIRouter, HTTPException, Request, status

from ai_engine.ollama.errors import OllamaModelUnavailableError, OllamaUnavailableError
from app.schemas.chat import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(payload: ChatRequest, request: Request) -> ChatResponse:
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail="Message cannot be blank.")
    try:
        result = request.app.state.chat_orchestrator.respond(message, payload.conversation_id)
    except OllamaModelUnavailableError as error:
        logger.warning("Local Ollama model unavailable: %s", error)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error)) from error
    except OllamaUnavailableError as error:
        logger.warning("Local Ollama unavailable: %s", error)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error)) from error
    return ChatResponse(response=result.response, conversation_id=result.conversation_id, model=result.model)
