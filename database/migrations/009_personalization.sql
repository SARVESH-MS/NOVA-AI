CREATE TABLE IF NOT EXISTS personalization_preferences (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL CHECK (category IN ('coding_preferences', 'response_style', 'language_preferences', 'learning_preferences')),
    preference_key TEXT NOT NULL,
    value TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT 'user_explicit',
    enabled INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(category, preference_key)
);
CREATE INDEX IF NOT EXISTS idx_personalization_preferences_enabled ON personalization_preferences (enabled, category);
