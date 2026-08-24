from ai_engine.wake_word.models import WakeWordStatus
class WakeWordService:
 def __init__(self,engine,wake_word,enabled=False,on_activated=None):self._engine,self._word,self._enabled,self._state,self._on_activated=engine,wake_word,enabled,'off',on_activated
 def start(self):
  self._engine.start();self._enabled=True;self._state='listening';return self.status()
 def stop(self):
  self._engine.stop();self._enabled=False;self._state='off';return self.status()
 def activated(self):
  self._state='activated'
  if self._on_activated:self._on_activated()
 def completed(self):self._state='listening' if self._enabled else 'off'
 def failed(self):self._state='error'
 def status(self):return WakeWordStatus(self._enabled,self._word,self._state)
