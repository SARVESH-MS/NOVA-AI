# Phase 5: Local Piper TTS Setup

Install the updated backend dependencies:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

Place the Piper voice files here:

```text
data/models/piper/en_US-lessac-medium.onnx
data/models/piper/en_US-lessac-medium.onnx.json
```

The model download is a one-time setup operation; synthesis and playback are local/offline afterward. Start NOVA, then select **Speak** beneath a NOVA reply. To test directly:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/tts/speak -ContentType application/json -Body '{"text":"Hello, I am NOVA"}'
```

Temporary WAV files are deleted after playback. Automated tests use fakes and need no speaker, model, or internet.
