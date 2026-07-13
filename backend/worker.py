"""Run-worker entrypoint (RUN_BACKEND=redis).

Executes queued run segments off the `agent_runs` RQ queue. Each job is `run.run_segment(run_id,
kind, data)` → `_drive(...)`, i.e. it runs the graph from the last checkpoint to the next human gate
(or to completion), publishing progress through the Redis-backed Coordinator so any API worker's SSE
stream sees it. Scale run-throughput by starting more of these; scale API concurrency independently.

Run:
    RUN_BACKEND=redis python -m backend.worker
    # or: RUN_BACKEND=redis rq worker -u "$REDIS_URL" agent_runs

The graph + Postgres checkpointer are warmed once per worker so the first job isn't a cold init. The
learning store/DB are the SAME Postgres as the API — the self-evolving rubric/feedback is shared,
untouched.
"""
from __future__ import annotations

from redis import Redis
from rq import Queue, SimpleWorker

from backend.settings import settings

QUEUE_NAME = "agent_runs"


def main() -> None:
    # SimpleWorker runs each job IN THIS PROCESS (no per-job os.fork). Critical here: the graph's
    # long-lived Postgres checkpointer/store pools are warmed once below and reused directly — a
    # forking worker would inherit those open psycopg connections across fork() and corrupt
    # checkpoint writes (observed: resume segments re-parked at the same gate, never advancing).
    # Scale run throughput by running MORE worker processes, not by forking within one.
    from backend.agent.graph import warm_agent   # compile graph + checkpointer once per worker
    warm_agent()

    conn = Redis.from_url(settings.redis_url)
    worker = SimpleWorker([Queue(QUEUE_NAME, connection=conn)], connection=conn)
    worker.work(with_scheduler=False)


if __name__ == "__main__":
    main()
