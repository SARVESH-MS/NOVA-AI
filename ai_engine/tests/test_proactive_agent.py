from datetime import datetime, timezone
from types import SimpleNamespace

from ai_engine.proactive_agent.proactive_rules import ProactiveRules


def test_due_scheduled_event_becomes_suggestion():
    event = SimpleNamespace(status="pending", trigger_time="2020-01-01T00:00:00Z", trigger_type="scheduled_reminder", title="Review NOVA", description="today")
    assert ProactiveRules().suggestions([event], datetime(2021, 1, 1, tzinfo=timezone.utc)) == ["Reminder — Review NOVA: today"]


def test_future_event_is_not_suggested():
    event = SimpleNamespace(status="pending", trigger_time="2099-01-01T00:00:00Z", trigger_type="scheduled_reminder", title="Later", description="")
    assert ProactiveRules().suggestions([event], datetime(2021, 1, 1, tzinfo=timezone.utc)) == []
