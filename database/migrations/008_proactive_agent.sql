CREATE TABLE IF NOT EXISTS proactive_events (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    trigger_type TEXT NOT NULL CHECK (trigger_type IN ('scheduled_reminder', 'incomplete_task_reminder', 'conversation_follow_up_reminder')),
    trigger_time TEXT,
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'completed')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_triggered_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_proactive_events_pending_time
    ON proactive_events (status, trigger_time);
