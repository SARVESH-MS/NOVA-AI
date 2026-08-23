"""Local service health endpoint."""

from datetime import UTC, datetime

from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

from app.schemas.health import HealthResponse

router = APIRouter(tags=["system"])


@router.get("/health", response_model=HealthResponse)
def health_check(request: Request) -> HealthResponse | JSONResponse:
    database_healthy = request.app.state.database.is_healthy()
    response = HealthResponse(
        status="healthy" if database_healthy else "degraded",
        service="nova-backend",
        timestamp=datetime.now(UTC),
        database="healthy" if database_healthy else "unavailable",
    )
    if database_healthy:
        return response
    return JSONResponse(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, content=response.model_dump(mode="json"))
