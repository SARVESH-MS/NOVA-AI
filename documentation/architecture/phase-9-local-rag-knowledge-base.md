# Phase 9: Local RAG Knowledge Base

Local documents are uploaded from the Electron UI to the localhost FastAPI backend, where text is extracted, chunked, locally embedded with the Phase 7 embedding engine, and saved in SQLite. On chat, only a bounded similarity-ranked set of chunks is separated into a `Relevant local knowledge` prompt section. No original documents or embeddings leave the device.
