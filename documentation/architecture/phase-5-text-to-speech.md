# Phase 5: Local Text-to-Speech

```text
NOVA text response → explicit Speak request → TtsService → local Piper ONNX voice → Windows speaker
```

`POST /api/v1/tts/speak` accepts explicitly selected text only. `TtsService` creates a temporary WAV file in `data/temp/audio/`, asks Piper to synthesize it, plays it locally through the Windows audio API, and removes the file in all completion/error paths.

Piper loads `en_US-lessac-medium.onnx` and its matching `.onnx.json` file from `data/models/piper/`. No response is automatically spoken: the Electron user must select **Speak**.
