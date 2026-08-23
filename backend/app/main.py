"""FastAPI application entry point for NOVA AI."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes.health import router as health_router
from app.core.database import build_database
from app.core.logging import configure_logging
from app.core.settings import get_settings
from app.security import ActionValidator, AuditLogger, ConfirmationManager, PermissionManager, PolicyEngine
from ai_engine.speech_to_text.audio_capture import AudioCapture
from ai_engine.speech_to_text.voice_service import VoiceService
from ai_engine.speech_to_text.whisper_engine import WhisperEngine
from app.api.routes.voice import router as voice_router

logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(application: FastAPI):
    configure_logging(settings)
    database = build_database(settings)
    database.initialize()
    application.state.database = database
    permissions = PermissionManager()
    policy = PolicyEngine()
    application.state.permission_manager = permissions
    application.state.policy_engine = policy
    application.state.confirmation_manager = ConfirmationManager()
    application.state.action_validator = ActionValidator(permissions, policy, AuditLogger(database))
    application.state.voice_service = VoiceService(
        capture=AudioCapture(settings.voice_sample_rate, settings.voice_input_device),
        whisper=WhisperEngine(settings.whisper_model, settings.project_path(settings.whisper_models_path)),
        temporary_directory=settings.project_path(settings.voice_temp_audio_path),
        max_duration_seconds=settings.voice_max_duration_seconds,
    )
    logger.info("%s backend started on %s:%s", settings.app_name, settings.host, settings.port)
    yield
    application.state.voice_service.shutdown()
    logger.info("%s backend stopped", settings.app_name)


app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=[],
)
app.include_router(health_router, prefix="/api/v1")
app.include_router(voice_router, prefix="/api/v1")


@app.exception_handler(Exception)
async def unhandled_exception_handler(_: Request, error: Exception) -> JSONResponse:
    logger.exception("Unhandled backend error", exc_info=error)
    return JSONResponse(status_code=500, content={"detail": "An internal NOVA error occurred."})
