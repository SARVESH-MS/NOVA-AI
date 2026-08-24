# Phase 13 Setup

Set `NOVA_PROACTIVE_AGENT_ENABLED=true` (or set `proactive_agent_enabled` in `settings.json`) to enable the local scheduler. Leave it `false` to disable proactive processing entirely. Create reminders through the local Electron panel or `POST /api/v1/proactive/events`; use ISO-8601 UTC times such as `2026-08-24T12:00:00Z`.

The scheduler is local and only evaluates existing user-created events. It does not create reminders automatically or show external/OS notifications.
