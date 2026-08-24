from dataclasses import asdict

from fastapi import APIRouter, HTTPException, Request

from ai_engine.proactive_agent.errors import ProactiveAgentError
from app.schemas.proactive_agent import ProactiveEventCreate, ProactiveEventUpdate, ProactiveEventView

router = APIRouter(prefix="/proactive/events", tags=["proactive-assistant"])


def _view(event):
    return ProactiveEventView(**asdict(event))


@router.post("", response_model=ProactiveEventView)
def create_event(payload: ProactiveEventCreate, request: Request):
    try:
        return _view(request.app.state.proactive_service.create(**payload.model_dump()))
    except ProactiveAgentError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error


@router.get("", response_model=list[ProactiveEventView])
def list_events(request: Request):
    return [_view(event) for event in request.app.state.proactive_service.list()]


@router.get("/status")
def status(request: Request):
    scheduler = request.app.state.proactive_scheduler
    return {"enabled": request.app.state.proactive_service.enabled, "scheduler_running": scheduler.running, "suggestions": request.app.state.proactive_service.suggestions()}


@router.put("/{event_id}", response_model=ProactiveEventView)
def update_event(event_id: str, payload: ProactiveEventUpdate, request: Request):
    try:
        return _view(request.app.state.proactive_service.update(event_id, **payload.model_dump()))
    except KeyError as error:
        raise HTTPException(status_code=404, detail="Proactive event not found") from error


@router.delete("/{event_id}", status_code=204)
def delete_event(event_id: str, request: Request):
    if not request.app.state.proactive_service.delete(event_id):
        raise HTTPException(status_code=404, detail="Proactive event not found")


@router.post("/{event_id}/complete", response_model=ProactiveEventView)
def complete_event(event_id: str, request: Request):
    try:
        return _view(request.app.state.proactive_service.complete(event_id))
    except KeyError as error:
        raise HTTPException(status_code=404, detail="Proactive event not found") from error
