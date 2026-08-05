"""Learning-trend eval — does the self-learning actually make questions better OVER TIME?

The claim we want to test with evidence, not assertion: as the agent accumulates learned feedback
rules, its questions should pass the rubric on the FIRST try more often (fewer auto-fix rounds
needed). This harness mines the durable event log — ZERO extra LLM cost — and reports the trend.

For every past run it recovers, from `agent_step_events`:
  • first-pass green rate = round-1 `critic` events with band="green" / all round-1 critic events
    (i.e. how good the questions were BEFORE any optimize round — the cleanest generator-quality signal)
  • rounds to converge   = the rubric loop's round count (fewer = better first-try quality)
and pairs each run with how many feedback rules had been LEARNED before that run started
(cumulative timestamped `feedback` events). It then shows the metric across chronological buckets
and the correlation with rules-learned.

IMPORTANT (honesty): this is OBSERVATIONAL/correlational — different runs use different sessions,
and other things change over time (prompts, models). A rising trend is supportive evidence, not
proof of causation. The causal test is an A/B (regenerate one benchmark session with feedback ON vs
OFF and score both with a neutral critic) — see --help note; that one costs LLM calls.

Run:  PYTHONPATH=. python scripts/eval_learning_trend.py [--buckets 4] [--json]
"""
from __future__ import annotations

import argparse
import json

from backend.db import connect as db_connect


def _fetch():
    """Pull the raw signal in three cheap queries. Returns (runs, critic_by_run, feedback_ts)."""
    # `db_connect()` pins `search_path` (Neon's pooled endpoint hands out an empty one, which makes
    # every bare table name fail); it defaults to `settings.agent_dsn`. See backend/db.py.
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT run_id, workflow, started_at FROM agent_runs ORDER BY started_at ASC")
            runs = [{"run_id": r[0], "workflow": r[1], "started_at": r[2]} for r in cur.fetchall()]

            # Round-1 critic verdicts per run (band tells first-pass pass/fail).
            cur.execute("SELECT run_id, payload FROM agent_step_events WHERE node = 'critic'")
            critic: dict[str, dict] = {}
            for run_id, p in cur.fetchall():
                if not isinstance(p, dict) or int(p.get("round", 1)) != 1:
                    continue
                d = critic.setdefault(run_id, {"green": 0, "total": 0})
                d["total"] += 1
                if p.get("band") == "green":
                    d["green"] += 1

            # Rounds-to-converge per run (rubric_done carries the round count on newer runs).
            cur.execute("SELECT run_id, payload FROM agent_step_events WHERE node = 'rubric_done'")
            rounds: dict[str, int] = {}
            for run_id, p in cur.fetchall():
                if isinstance(p, dict) and p.get("rounds") is not None:
                    rounds[run_id] = int(p["rounds"])

            # When each feedback rule was learned (timestamped) → cumulative-rules-over-time.
            cur.execute("SELECT ts FROM agent_step_events WHERE node = 'feedback' ORDER BY ts ASC")
            feedback_ts = [r[0] for r in cur.fetchall()]
    return runs, critic, rounds, feedback_ts


def _pearson(xs: list[float], ys: list[float]) -> float | None:
    """Plain Pearson correlation (no numpy). None if undefined."""
    n = len(xs)
    if n < 3:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx == 0 or syy == 0:
        return None
    return sxy / (sxx ** 0.5 * syy ** 0.5)


def analyze(buckets: int = 4) -> dict:
    runs, critic, rounds, feedback_ts = _fetch()

    rows = []
    for r in runs:
        c = critic.get(r["run_id"])
        if not c or c["total"] == 0:
            continue  # no scored questions (e.g. interview / failed-early run) — nothing to measure
        learned_before = sum(1 for ts in feedback_ts if ts < r["started_at"])
        rows.append({
            "run_id": r["run_id"],
            "started_at": r["started_at"].isoformat() if r["started_at"] else None,
            "questions": c["total"],
            "first_pass_green_rate": round(c["green"] / c["total"], 4),
            "rounds_to_converge": rounds.get(r["run_id"]),
            "rules_learned_before": learned_before,
        })

    result = {
        "runs_with_scoring": len(rows),
        "total_feedback_rules_learned": len(feedback_ts),
        "buckets": [],
        "correlation_rules_vs_firstpass": _pearson(
            [x["rules_learned_before"] for x in rows],
            [x["first_pass_green_rate"] for x in rows],
        ),
        "rows": rows,
    }

    # Chronological buckets: mean first-pass green rate + mean rules-learned per bucket.
    if len(rows) >= buckets:
        size = len(rows) // buckets
        for i in range(buckets):
            lo = i * size
            hi = len(rows) if i == buckets - 1 else (i + 1) * size
            chunk = rows[lo:hi]
            rr = [x["rounds_to_converge"] for x in chunk if x["rounds_to_converge"] is not None]
            result["buckets"].append({
                "bucket": i + 1,
                "runs": len(chunk),
                "avg_rules_learned_before": round(sum(x["rules_learned_before"] for x in chunk) / len(chunk), 1),
                "avg_first_pass_green_rate": round(sum(x["first_pass_green_rate"] for x in chunk) / len(chunk), 4),
                "avg_rounds_to_converge": round(sum(rr) / len(rr), 2) if rr else None,
            })
    return result


def _print(res: dict) -> None:
    print(f"\nLearning-trend eval — {res['runs_with_scoring']} scored runs, "
          f"{res['total_feedback_rules_learned']} feedback rules learned to date\n")
    if not res["buckets"]:
        print("Not enough scored runs to bucket a trend yet.")
        return
    print("Chronological buckets (oldest → newest):")
    print(f"  {'bucket':<8}{'runs':<6}{'avg rules learned':<20}{'first-pass green':<20}{'avg rounds':<12}")
    for b in res["buckets"]:
        gr = f"{b['avg_first_pass_green_rate']*100:.1f}%"
        rc = "—" if b["avg_rounds_to_converge"] is None else f"{b['avg_rounds_to_converge']}"
        print(f"  {b['bucket']:<8}{b['runs']:<6}{b['avg_rules_learned_before']:<20}{gr:<20}{rc:<12}")
    corr = res["correlation_rules_vs_firstpass"]
    print(f"\nCorrelation (rules-learned-before → first-pass green rate): "
          f"{'n/a' if corr is None else f'{corr:+.3f}'}")
    if corr is not None:
        verdict = ("supports 'it's improving'" if corr > 0.15
                   else "no clear improvement signal" if corr > -0.15
                   else "NEGATIVE — first-pass quality is not rising with more rules")
        print(f"Interpretation: {verdict} (observational — see the causal-A/B note in --help).")
    print()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--buckets", type=int, default=4, help="chronological buckets for the trend (default 4)")
    ap.add_argument("--json", action="store_true", help="emit the full result as JSON (incl. per-run rows)")
    args = ap.parse_args(argv)
    res = analyze(buckets=max(2, args.buckets))
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        _print(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
