import logging
from threading import Event, Thread

logger = logging.getLogger(__name__)


class ProactiveScheduler:
    """A local in-process polling scheduler; it never performs system actions."""

    def __init__(self, service, interval_seconds: int = 30) -> None:
        self._service, self._interval = service, interval_seconds
        self._stop = Event()
        self._thread: Thread | None = None

    @property
    def running(self) -> bool:
        return bool(self._thread and self._thread.is_alive())

    def start(self) -> None:
        if self.running:
            return
        self._stop.clear()
        self._thread = Thread(target=self._run, name="nova-proactive-scheduler", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2)

    def check_pending_events(self) -> list[str]:
        return self._service.suggestions(mark_triggered=True)

    def _run(self) -> None:
        while not self._stop.wait(self._interval):
            try:
                self.check_pending_events()
            except Exception:
                logger.exception("Local proactive event check failed")
