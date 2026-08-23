# Running Phase 1

## Backend

From `backend`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/api/v1/health`. A healthy response confirms logging, application startup, SQLite initialization, and migrations.

To run the backend tests:

```powershell
python -m pytest -q
```

## Frontend

In another terminal, from `frontend`:

```powershell
npm install
npm run dev
```

Electron opens NOVA AI. Its header should show **Local backend connected** while the backend is running. The initial run creates `data/nova.db` and `data/logs/nova.log`.

For a frontend type-check and production renderer build:

```powershell
npm run build
```
