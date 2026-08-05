"""Prune old per-run bookkeeping — provenance, the SSE event log, and LangGraph checkpoints (A7).

These grow one-per-LLM-call / per-event / per-node-transition and are NEVER cleaned up, so the DB bloats
over time. This removes that trace data ONLY for runs that FINISHED more than `--days` ago. It never
touches courses, questions, prerequisites, feedback, the rubric, users, or the run registry itself
(`agent_runs` rows stay, so history still lists past runs — only their heavy internals are dropped).

Dry-run by default (read-only). Review the counts, then re-run with `--apply`.

    python -m backend.agent.prune_history                    # show what would be pruned (>30d)
    python -m backend.agent.prune_history --days 30 --apply  # actually prune
"""
from __future__ import annotations

import argparse

from backend.db import connect

_CHECKPOINT_TABLES = ["checkpoint_writes", "checkpoint_blobs", "checkpoints"]  # child → parent order


def main() -> None:
    ap = argparse.ArgumentParser(description="Prune old finished-run trace data.")
    ap.add_argument("--days", type=int, default=30, help="prune runs finished more than N days ago")
    ap.add_argument("--apply", action="store_true", help="actually delete (default: dry-run)")
    args = ap.parse_args()

    with connect() as c:
        cur = c.cursor()
        cur.execute(
            "SELECT run_id FROM agent_runs "
            "WHERE finished_at IS NOT NULL AND finished_at < now() - (%s || ' days')::interval",
            (args.days,),
        )
        runs = [r[0] for r in cur.fetchall()]
        print(f"finished runs older than {args.days}d: {len(runs)}")
        if not runs:
            print("nothing to prune.")
            return

        cur.execute(
            "SELECT count(*) FROM store WHERE split_part(prefix,'.',1)='provenance' "
            "AND split_part(prefix,'.',2) = ANY(%s)", (runs,))
        prov = cur.fetchone()[0]
        cur.execute("SELECT count(*) FROM agent_step_events WHERE run_id = ANY(%s)", (runs,))
        events = cur.fetchone()[0]
        cps: dict[str, object] = {}
        for t in _CHECKPOINT_TABLES:
            try:
                cur.execute(f"SELECT count(*) FROM {t} WHERE thread_id = ANY(%s)", (runs,))
                cps[t] = cur.fetchone()[0]
            except Exception:
                cps[t] = "(table n/a)"

        print(f"  provenance rows      : {prov}")
        print(f"  agent_step_events    : {events}")
        print(f"  checkpoint rows      : {cps}")

        if not args.apply:
            print("\n(dry-run — nothing deleted; pass --apply to prune)")
            return

        cur.execute(
            "DELETE FROM store WHERE split_part(prefix,'.',1)='provenance' "
            "AND split_part(prefix,'.',2) = ANY(%s)", (runs,))
        cur.execute("DELETE FROM agent_step_events WHERE run_id = ANY(%s)", (runs,))
        for t in _CHECKPOINT_TABLES:
            try:
                cur.execute(f"DELETE FROM {t} WHERE thread_id = ANY(%s)", (runs,))
            except Exception:
                pass
        c.commit()
        print(f"\n✅ pruned {prov} provenance + {events} events + checkpoints for {len(runs)} finished runs")


if __name__ == "__main__":
    main()
