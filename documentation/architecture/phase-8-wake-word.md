# Phase 8: Wake Word

When the user explicitly enables wake-word mode, openWakeWord processes short local microphone frames in memory only. No listener frames are saved. Detection changes NOVA to activated state and starts the existing bounded voice capture; existing temporary-audio cleanup applies.
