from dataclasses import asdict
from fastapi import APIRouter, HTTPException, Request
from ai_engine.personalization.errors import SensitivePreferenceError
from app.schemas.personalization import PreferenceCreate, PreferenceUpdate, PreferenceView

router = APIRouter(prefix="/preferences", tags=["personalization"])

def view(item): return PreferenceView(**asdict(item))

@router.post("", response_model=PreferenceView)
def create(payload: PreferenceCreate, request: Request):
    try: return view(request.app.state.personalization_service.create(**payload.model_dump()))
    except (ValueError, SensitivePreferenceError) as error: raise HTTPException(422, str(error)) from error

@router.get("", response_model=list[PreferenceView])
def list_preferences(request: Request): return [view(item) for item in request.app.state.personalization_service.list()]

@router.get("/{identifier}", response_model=PreferenceView)
def get_preference(identifier: str, request: Request):
    try: return view(request.app.state.personalization_service.get(identifier))
    except KeyError as error: raise HTTPException(404, "Preference not found") from error

@router.put("/{identifier}", response_model=PreferenceView)
def update(identifier: str, payload: PreferenceUpdate, request: Request):
    try: return view(request.app.state.personalization_service.update(identifier, **payload.model_dump()))
    except KeyError as error: raise HTTPException(404, "Preference not found") from error
    except (ValueError, SensitivePreferenceError) as error: raise HTTPException(422, str(error)) from error

@router.delete("/{identifier}", status_code=204)
def delete(identifier: str, request: Request):
    if not request.app.state.personalization_service.delete(identifier): raise HTTPException(404, "Preference not found")

@router.delete("", status_code=204)
def clear(request: Request): request.app.state.personalization_service.clear()
