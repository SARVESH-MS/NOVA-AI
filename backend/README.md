# Backend

The FastAPI service running locally on the laptop. It owns API endpoints, configuration, request validation, orchestration of NOVA modules, and local event streaming to the desktop application.

- `app/api/` — HTTP and WebSocket routes.
- `app/core/` — configuration, logging, and application lifecycle.
- `app/models/` — internal domain models.
- `app/schemas/` — validated API request and response schemas.
- `app/services/` — business services coordinating AI, automation, and storage.
- `tests/` — backend unit and integration tests.
