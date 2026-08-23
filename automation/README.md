# Automation

Guarded Windows automation tools. This module must only perform validated and approved actions requested through the backend safety policy.

- `desktop/` — mouse, keyboard, and application launching through PyAutoGUI.
- `windows/` — Windows-native window and application interaction through PyWin32.
- `vision/` — screenshot analysis and template matching through OpenCV.
- `safety/` — allowlists, action-risk classification, confirmations, and emergency stop behavior.
- `tests/` — automation tests; dangerous actions must be mocked by default.
