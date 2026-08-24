CREATE TABLE IF NOT EXISTS self_learning_feedback (
    id TEXT PRIMARY KEY,
    feedback_type TEXT NOT NULL CHECK (feedback_type IN ('response_style', 'coding_style', 'explanation_style', 'language_style')),
    input_context TEXT NOT NULL DEFAULT '',
    preferred_behavior TEXT NOT NULL,
    confidence REAL NOT NULL DEFAULT 1.0 CHECK (confidence >= 0 AND confidence <= 1),
    enabled INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_self_learning_feedback_enabled ON self_learning_feedback (enabled, feedback_type);
