CREATE TABLE IF NOT EXISTS memories (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL DEFAULT 'local-user',
    content TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN ('preference', 'personal_context', 'project', 'instruction', 'general')),
    importance TEXT NOT NULL CHECK (importance IN ('low', 'medium', 'high')),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_accessed_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_memories_user_updated ON memories(user_id, updated_at DESC);
CREATE INDEX IF NOT EXISTS idx_memories_category ON memories(category);
