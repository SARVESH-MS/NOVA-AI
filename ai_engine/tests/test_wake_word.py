from ai_engine.wake_word.wake_word_service import WakeWordService
class E:
 def __init__(self):self.started=False
 def start(self):self.started=True
 def stop(self):self.started=False
def test_start_stop():
 e=E();s=WakeWordService(e,'nova');assert s.start().state=='listening' and e.started;assert s.stop().state=='off' and not e.started
