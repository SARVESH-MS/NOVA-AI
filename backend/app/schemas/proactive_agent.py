from typing import Literal

from pydantic import BaseModel, Field


class ProactiveEventCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=2000)
    trigger_type: Literal["scheduled_reminder", "incomplete_task_reminder", "conversation_follow_up_reminder"]
    trigger_time: str | None = None


class ProactiveEventUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)
    trigger_type: Literal["scheduled_reminder", "incomplete_task_reminder", "conversation_follow_up_reminder"] | None = None
    trigger_time: str | None = None
    status: Literal["pending", "completed"] | None = None


class ProactiveEventView(ProactiveEventCreate):
    id: str
    status: str
    created_at: str | None = None
    last_triggered_at: str | None = None
