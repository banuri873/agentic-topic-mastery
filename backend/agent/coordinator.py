"""Run-state coordination seam — the ONE place run liveness, stop signals, and the live event
fan-out are kept, so they can live in-process (single worker) OR in Redis (many workers).

Before this module those three concerns were module-level globals in `run.py` / `events.py` /
`cancellation.py` (`_ACTIVE`, `_BUSES`, `_STOP`), which is why the app was single-process. Routing
them through a `Coordinator` lets multiple API + run-worker processes coordinate without changing any
node code — `emit()` and `check_stop()` keep their exact signatures.

Two implementations, chosen by `settings.run_backend`:
- `InProcessCoordinator` (default, "memory"): dicts/locks/queues. Single-process behavior is
  preserved; for the common single-viewer case the SSE stream is byte-for-byte what it was. It also
  now gives each SSE subscriber its OWN queue (fixes the multi-viewer event-stealing bug) and evicts
  a run's buffers a short while after it closes (fixes the unbounded-`_BUSES` growth).
- `RedisCoordinator` ("redis"): a Redis SET for the single-driver registry, per-run heartbeat keys
  (so a crashed worker's run becomes recoverable), stop keys, and pub/sub for live events. Durable
  history + the run registry stay in Postgres (`agent_step_events` / `agent_runs`); `replay()` reads
  the durable log so an API worker that never held the run can still replay it.

`subscribe()` yields event dicts, or the `KEEPALIVE` sentinel on an idle tick (the SSE endpoint turns
that into an SSE comment), and ends when the stream is closed.
"""
from __future__ import annotations

import json
import queue
import threading
import time
from abc import ABC, abstractmethod
from typing import Any, Dict, Iterator, List, Optional

from backend.settings import settings

KEEPALIVE = object()          # sentinel yielded by subscribe() on an idle tick
_IDLE_TICK = 15.0             # seconds between keepalives (matches the old bus.q.get timeout)
_EVICT_AFTER = 30.0           # seconds after close() before an in-process run's buffers are dropped


class Coordinator(ABC):
    # ── driver liveness / single-driver guard ───────────────────────────────────
    @abstractmethod
    def try_acquire_driver(self, run_id: str) -> bool: ...
    @abstractmethod
    def release_driver(self, run_id: str) -> None: ...
    @abstractmethod
    def is_live(self, run_id: str) -> bool: ...
    @abstractmethod
    def live_count(self) -> int: ...
    @abstractmethod
    def heartbeat(self, run_id: str) -> None: ...

    # ── cooperative stop signals ─────────────────────────────────────────────────
    @abstractmethod
    def request_stop(self, run_id: str, intent: str) -> None: ...
    @abstractmethod
    def get_stop(self, run_id: str) -> Optional[str]: ...
    @abstractmethod
    def pop_stop(self, run_id: str) -> Optional[str]: ...

    # ── live event transport ─────────────────────────────────────────────────────
    @abstractmethod
    def open_stream(self, run_id: str) -> None: ...
    @abstractmethod
    def publish(self, run_id: str, event: Dict[str, Any]) -> None: ...
    @abstractmethod
    def stream(self, run_id: str) -> Iterator[Any]: ...
    """Yield the run's history-so-far then live events (`KEEPALIVE` on idle); end when closed."""
    @abstractmethod
    def close_stream(self, run_id: str) -> None: ...


# ══════════════════════════════ in-process ══════════════════════════════════════

class _Bus:
    """Per-run live buffer: a replay history + a fan-out to each connected subscriber's own queue."""

    def __init__(self) -> None:
        self.history: List[Dict[str, Any]] = []
        self.subscribers: set[queue.Queue] = set()
        self.lock = threading.Lock()
        self.closed = False

    def publish(self, ev: Dict[str, Any]) -> None:
        with self.lock:
            self.history.append(ev)
            subs = list(self.subscribers)
        for q in subs:
            q.put(ev)

    def open_subscription(self) -> tuple[List[Dict[str, Any]], queue.Queue]:
        """Atomically snapshot the history AND register a fresh subscriber queue, so a subscriber
        never misses an event (gap-free) and never re-reads one already in its replay (dup-free)."""
        q: queue.Queue = queue.Queue()
        with self.lock:
            history = list(self.history)
            self.subscribers.add(q)
            if self.closed:
                q.put(None)   # already finished → let the subscriber end after replay
        return history, q

    def remove_subscriber(self, q: queue.Queue) -> None:
        with self.lock:
            self.subscribers.discard(q)

    def close(self) -> None:
        with self.lock:
            self.closed = True
            subs = list(self.subscribers)
        for q in subs:
            q.put(None)   # sentinel → every subscriber ends (not just the first)


class InProcessCoordinator(Coordinator):
    def __init__(self) -> None:
        self._buses: Dict[str, _Bus] = {}
        self._buses_lock = threading.Lock()
        self._active: set[str] = set()
        self._spawn_lock = threading.Lock()
        self._stop: Dict[str, str] = {}

    # driver
    def try_acquire_driver(self, run_id: str) -> bool:
        with self._spawn_lock:
            if run_id in self._active:
                return False
            self._active.add(run_id)
            return True

    def release_driver(self, run_id: str) -> None:
        self._active.discard(run_id)

    def is_live(self, run_id: str) -> bool:
        return run_id in self._active

    def live_count(self) -> int:
        return len(self._active)

    def heartbeat(self, run_id: str) -> None:
        pass  # nothing to refresh in-process (liveness is the set membership itself)

    # stop
    def request_stop(self, run_id: str, intent: str) -> None:
        self._stop[run_id] = intent

    def get_stop(self, run_id: str) -> Optional[str]:
        return self._stop.get(run_id)

    def pop_stop(self, run_id: str) -> Optional[str]:
        return self._stop.pop(run_id, None)

    # events
    def _get_bus(self, run_id: str, create: bool = True) -> Optional[_Bus]:
        with self._buses_lock:
            bus = self._buses.get(run_id)
            if bus is None and create:
                bus = _Bus()
                self._buses[run_id] = bus
            return bus

    def open_stream(self, run_id: str) -> None:
        self._get_bus(run_id, create=True)

    def publish(self, run_id: str, event: Dict[str, Any]) -> None:
        bus = self._get_bus(run_id, create=True)
        assert bus is not None
        bus.publish(event)

    def stream(self, run_id: str) -> Iterator[Any]:
        bus = self._get_bus(run_id, create=False)
        if bus is None:
            # No live buffer (finished + evicted, or never created here) → durable replay only.
            from backend.agent.events import load_history
            yield from load_history(run_id)
            return
        history, q = bus.open_subscription()
        try:
            for ev in history:
                yield ev
            while True:
                try:
                    ev = q.get(timeout=_IDLE_TICK)
                except queue.Empty:
                    yield KEEPALIVE
                    continue
                if ev is None:      # sentinel → stream closed
                    return
                yield ev
        finally:
            bus.remove_subscriber(q)

    def close_stream(self, run_id: str) -> None:
        bus = self._get_bus(run_id, create=False)
        if bus is None:
            return
        bus.close()
        # Evict the buffers a short while later so long-lived servers don't grow unbounded; durable
        # history in Postgres still serves any late reconnect via replay()'s load_history fallback.
        def _evict() -> None:
            with self._buses_lock:
                self._buses.pop(run_id, None)
        t = threading.Timer(_EVICT_AFTER, _evict)
        t.daemon = True
        t.start()


# ══════════════════════════════ redis ═══════════════════════════════════════════

class RedisCoordinator(Coordinator):
    """Cross-process coordinator. Liveness = membership in a Redis SET plus a per-run heartbeat key
    with TTL (so a crashed worker's run stops looking live and becomes recoverable). Live events go
    over pub/sub; replay comes from the durable Postgres log."""

    _ACTIVE_SET = "agent:active_drivers"
    _HEARTBEAT_TTL = 90          # seconds; refreshed by the driving worker via heartbeat()

    def __init__(self) -> None:
        import redis  # lazy: only needed in redis mode
        self._r = redis.Redis.from_url(settings.redis_url, decode_responses=True)

    def _hb_key(self, run_id: str) -> str:
        return f"agent:hb:{run_id}"

    def _stop_key(self, run_id: str) -> str:
        return f"agent:stop:{run_id}"

    def _chan(self, run_id: str) -> str:
        return f"agent:events:{run_id}"

    # driver
    def try_acquire_driver(self, run_id: str) -> bool:
        # SADD is atomic → exactly one caller gets the 1 (the single-driver guard).
        added = self._r.sadd(self._ACTIVE_SET, run_id) == 1
        if added:
            self._r.set(self._hb_key(run_id), "1", ex=self._HEARTBEAT_TTL)
        return added

    def release_driver(self, run_id: str) -> None:
        self._r.srem(self._ACTIVE_SET, run_id)
        self._r.delete(self._hb_key(run_id))

    def is_live(self, run_id: str) -> bool:
        # Live only if registered AND the heartbeat hasn't expired (crashed worker → not live).
        if not self._r.sismember(self._ACTIVE_SET, run_id):
            return False
        if self._r.exists(self._hb_key(run_id)):
            return True
        self._r.srem(self._ACTIVE_SET, run_id)   # stale registration → clean it up
        return False

    def live_count(self) -> int:
        return int(self._r.scard(self._ACTIVE_SET) or 0)

    def heartbeat(self, run_id: str) -> None:
        self._r.set(self._hb_key(run_id), "1", ex=self._HEARTBEAT_TTL)

    # stop
    def request_stop(self, run_id: str, intent: str) -> None:
        self._r.set(self._stop_key(run_id), intent, ex=3600)

    def get_stop(self, run_id: str) -> Optional[str]:
        return self._r.get(self._stop_key(run_id))

    def pop_stop(self, run_id: str) -> Optional[str]:
        p = self._r.pipeline()
        p.get(self._stop_key(run_id))
        p.delete(self._stop_key(run_id))
        val, _ = p.execute()
        return val

    # events
    def open_stream(self, run_id: str) -> None:
        pass  # channels are implicit in Redis pub/sub

    def publish(self, run_id: str, event: Dict[str, Any]) -> None:
        self._r.publish(self._chan(run_id), json.dumps(event))

    def stream(self, run_id: str) -> Iterator[Any]:
        from backend.agent.events import load_history   # durable log = the cross-process history
        pubsub = self._r.pubsub()
        pubsub.subscribe(self._chan(run_id))   # subscribe BEFORE replay so live events aren't lost
        try:
            for ev in load_history(run_id):
                yield ev                       # (a few dups with live are fine; client is idempotent)
            while True:
                msg = pubsub.get_message(ignore_subscribe_messages=True, timeout=_IDLE_TICK)
                if msg is None:
                    # Idle tick. Close only when the run is truly finished or stalled — NOT while it's
                    # parked at a gate between segments (is_live is briefly false then, but the run
                    # will resume and publish more, so the SSE stream must stay open).
                    from backend.agent.storage import get_run_status
                    st = get_run_status(run_id)
                    if st in ("done", "error", "dismissed"):
                        return
                    if st == "awaiting_human" or self.is_live(run_id):
                        yield KEEPALIVE
                        continue
                    return   # running but no live driver → stalled; client reconnects + recovers
                data = msg.get("data")
                if data is None:
                    continue
                ev = json.loads(data)
                if isinstance(ev, dict) and ev.get("__end__"):
                    return
                yield ev
        finally:
            try:
                pubsub.close()
            except Exception:
                pass

    def close_stream(self, run_id: str) -> None:
        self._r.publish(self._chan(run_id), json.dumps({"__end__": True}))


# ══════════════════════════════ singleton ═══════════════════════════════════════

_COORDINATOR: Optional[Coordinator] = None
_LOCK = threading.Lock()


def get_coordinator() -> Coordinator:
    global _COORDINATOR
    if _COORDINATOR is None:
        with _LOCK:
            if _COORDINATOR is None:
                backend = (getattr(settings, "run_backend", "memory") or "memory").strip().lower()
                _COORDINATOR = RedisCoordinator() if backend == "redis" else InProcessCoordinator()
    return _COORDINATOR
