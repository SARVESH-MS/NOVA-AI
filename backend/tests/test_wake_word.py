from fastapi.testclient import TestClient
from app.main import app
class S:
 def __init__(self):self.enabled=False
 def start(self):self.enabled=True;return self.status()
 def stop(self):self.enabled=False;return self.status()
 def status(self):
  from types import SimpleNamespace
  return SimpleNamespace(enabled=self.enabled,wake_word='nova',state='listening' if self.enabled else 'off')
def test_wake_word_api():
 with TestClient(app) as c:
  app.state.wake_word_service=S();assert c.post('/api/v1/wake-word/start').json()['enabled'];assert not c.post('/api/v1/wake-word/stop').json()['enabled']
