# Phase 2: Voice Recognition Setup

## Install dependencies

From `backend`, activate the existing virtual environment and install the updated dependency set:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

`faster-whisper`, `sounddevice`, and NumPy are now included. Ensure Windows has a working microphone and audio driver. The first transcription downloads the configured Whisper model to `data/models/whisper/`; start with `tiny.en`.

## Run and test microphone input

Start the backend:

```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a second PowerShell window, start a five-second recording:

```powershell
$session = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/voice/start -ContentType application/json -Body '{"duration_seconds":5}'
Start-Sleep -Seconds 6
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/voice/transcribe -ContentType application/json -Body ("{`"session_id`":`"" + $session.session_id + "`"}")
```

Speak while recording. A successful response contains `text`, `language`, and model name. It always reports `audio_deleted: true`; verify that the associated WAV file is absent from `data/temp/audio/` after success. The service also removes audio after a failed transcription, so recordings are never permanent storage.

## Automated checks

```powershell
python -m pytest -q
```

The tests use fake microphone and Whisper implementations; they do not use audio hardware or download models.
