# Phase 3: Local AI Brain Setup

## Ollama

Install Ollama for Windows, then open PowerShell and download the recommended CPU-friendly model:

```powershell
ollama pull qwen2.5:3b
```

Alternative model:

```powershell
ollama pull llama3.2:3b
```

Ollama must run locally at `http://127.0.0.1:11434`. To select the fallback, set `NOVA_OLLAMA_MODEL=llama3.2:3b` in your local `.env` file or update the uncommitted local configuration.

## Run and test

Install backend dependencies, then start the service:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In another PowerShell terminal:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/chat -ContentType application/json -Body '{"message":"Hello NOVA"}'
```

Start the Electron frontend from `frontend` with `npm install` and `npm run dev`. Send a message in the chat interface. The first reply returns a `conversation_id`; later UI messages automatically reuse it for local context.

Automated checks:

```powershell
cd backend
python -m pytest -q
cd ..\frontend
npm run build
```
