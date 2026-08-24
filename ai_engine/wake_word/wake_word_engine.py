"""In-memory local wake-word listener; it never writes listening frames to disk."""
from __future__ import annotations
import logging
from threading import Event, Thread
from pathlib import Path
from ai_engine.wake_word.errors import WakeWordError, WakeWordModelError

logger=logging.getLogger(__name__)
class WakeWordEngine:
    def __init__(self, wake_word:str, model_path:Path, on_detected):
        self.wake_word,self._model_path,self._callback=wake_word.lower(),model_path,on_detected; self._stop=Event(); self._thread=None
    @property
    def listening(self): return self._thread is not None and self._thread.is_alive()
    def start(self):
        if self.listening:return
        if not self._model_path.is_file(): raise WakeWordModelError("Required local model missing. Run scripts/setup_models.ps1.")
        self._stop.clear(); self._thread=Thread(target=self._listen,daemon=True,name='nova-wake-word'); self._thread.start()
    def stop(self):
        self._stop.set()
        if self._thread:self._thread.join(timeout=2); self._thread=None
    def _listen(self):
        try:
            import numpy as np, sounddevice as sd
            from openwakeword.model import Model
            model=Model(wakeword_models=[str(self._model_path)])
            def frame(indata,frames,time,status):
                if self._stop.is_set(): raise sd.CallbackStop
                score=model.predict(np.asarray(indata[:,0],dtype=np.int16)).get(self.wake_word,0)
                if score>=0.5:
                    logger.info('Wake word detected locally')
                    Thread(target=self._callback, name='nova-wake-activation', daemon=True).start()
                    raise sd.CallbackStop
            with sd.InputStream(samplerate=16000,channels=1,dtype='int16',blocksize=1280,callback=frame): self._stop.wait()
        except Exception as error:
            if not self._stop.is_set(): logger.exception('Wake word listener failed: %s',error)
