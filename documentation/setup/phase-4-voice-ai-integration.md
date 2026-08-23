# Phase 4: Voice AI Conversation

Start Ollama with an installed local model and start the NOVA backend and Electron frontend using the Phase 2 and Phase 3 setup guides. The voice and chat models must both be available locally.

In the Electron window, select **Talk to NOVA** and speak during the five-second recording window. The UI displays the transcript and local AI text response when complete. It does not speak the reply and does not perform actions.

For direct API testing:

```powershell
$session = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/voice/start -ContentType application/json -Body '{"duration_seconds":5}'
Start-Sleep -Seconds 6
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/voice-chat -ContentType application/json -Body ("{`"session_id`":`"" + $session.session_id + "`"}")
```

Run automated checks with `python -m pytest -q` from `backend` and `npm run build` from `frontend`. The automated suite replaces microphone, Whisper, and Ollama with fakes.
