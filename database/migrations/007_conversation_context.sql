CREATE TABLE IF NOT EXISTS conversation_context_metadata (conversation_id TEXT PRIMARY KEY REFERENCES conversations(id) ON DELETE CASCADE, metadata_json TEXT NOT NULL DEFAULT '{}', cleared_at TEXT);
