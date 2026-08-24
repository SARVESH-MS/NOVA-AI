CREATE TABLE IF NOT EXISTS reasoning_history (
    id TEXT PRIMARY KEY,
    user_query TEXT NOT NULL,
    reasoning_type TEXT NOT NULL,
    input_sources TEXT NOT NULL,
    reasoning_summary TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_reasoning_history_created ON reasoning_history (created_at DESC);
