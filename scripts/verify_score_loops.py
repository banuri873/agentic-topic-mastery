"""Offline verification for the converge-until-pass rubric loop (Part B).

No API, no DB, no LLM — it monkeypatches the module-level critic/optimize/briefing seams in
`backend.agent.rubric` with a deterministic fake and drives `rubric_score()` through three
scenarios, asserting the loop now iterates past the old fixed cap of 2 and stops for the right
reason (converged / ceiling / no_improvement). The variant loop shares the identical structure
(`backend.agent.variants.variants_score`), so proving the rubric loop covers both.

Run:  PYTHONPATH=. python scripts/verify_score_loops.py
"""
from __future__ import annotations

import backend.agent.rubric as rubric
from backend.domain.models import Question
from backend.settings import settings


class _FakeCritic:
    """Deterministic critic: each question starts with `start` unmet checkpoints; every time it is
    scored, its unmet count drops by `step` (so re-scoring models the optimizer making progress)."""

    def __init__(self, start: int, step: int):
        self.start, self.step = start, step
        self._unmet: dict[str, int] = {}

    def __call__(self, run_id, set_content, ck_block, batch, fb):
        out: dict[str, dict] = {}
        for q in batch:
            cur = self._unmet.get(q.qid, self.start)
            met = {f"c{i}": (i >= cur) for i in range(self.start)}   # first `cur` are False
            out[q.qid] = {
                "qid": q.qid, "met": met, "passed": cur == 0,
                "band": "green" if cur == 0 else "red",
                "points": self.start - cur, "max_points": self.start,
                "category_points": {}, "category_min": {}, "reasons": {},
            }
            self._unmet[q.qid] = max(0, cur - self.step)   # advance for the next scoring wave
        return out


def _install_stubs(critic: _FakeCritic, events: list):
    rubric._run_critic_batch = critic
    rubric._run_optimize = lambda run_id, label, content, failing, scores: list(failing)  # "rewrite" = same
    rubric._run_briefings = lambda run_id, excerpt, nongreen, scores: {}
    rubric._render_checkpoints = lambda per_q: ""
    rubric._fb_block = lambda category=None, query="": ""
    rubric.load_rubric = lambda store: {"checkpoints": []}
    rubric.app_store = lambda: None
    rubric.check_stop = lambda run_id: None
    rubric.structural_ok = lambda q: (True, "")
    rubric.emit = lambda run_id, node, payload, level="info": events.append((node, payload))


def _run(start: int, step: int, n: int):
    events: list = []
    _install_stubs(_FakeCritic(start, step), events)
    qs = [Question(qid=f"q{i}", question_key=f"k{i}", set_label="set_a",
                   question_text=f"Q{i}", options={"OPTION_1": "a", "OPTION_2": "b", "OPTION_3": "c"},
                   correct_option="OPTION_1", explanation="because") for i in range(n)]
    result = rubric.rubric_score({"run_id": "t", "rubric_questions": qs, "set_plan": {}})
    loop_evt = next(p for node, p in events if node == "rubric_loop")
    return result, loop_evt


def main() -> int:
    ceiling = settings.rubric_max_rounds
    assert ceiling >= 3, f"test assumes ceiling >= 3 (got {ceiling}); set RUBRIC_MAX_ROUNDS>=3"
    failures = []

    # 1) Converges in 3 rounds — proves the loop now exceeds the old cap of 2.
    res, evt = _run(start=2, step=1, n=3)
    ok = res["rubric_iteration"] == 3 and evt["stop_reason"] == "converged" and res["flagged_for_human"] == []
    print(f"[1] converge      rounds={res['rubric_iteration']} reason={evt['stop_reason']} "
          f"flagged={len(res['flagged_for_human'])}  -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        failures.append("converge")

    # 2) Ceiling fires — always progressing but never reaching zero within the ceiling.
    res, evt = _run(start=50, step=1, n=2)
    ok = res["rubric_iteration"] == ceiling and evt["stop_reason"] == "ceiling" and len(res["flagged_for_human"]) == 2
    print(f"[2] ceiling       rounds={res['rubric_iteration']} reason={evt['stop_reason']} "
          f"flagged={len(res['flagged_for_human'])}  -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        failures.append("ceiling")

    # 3) No-improvement — unmet count never drops; stop at round 2, item flagged (not dropped).
    res, evt = _run(start=2, step=0, n=1)
    ok = res["rubric_iteration"] == 2 and evt["stop_reason"] == "no_improvement" and len(res["flagged_for_human"]) == 1
    print(f"[3] no-improve    rounds={res['rubric_iteration']} reason={evt['stop_reason']} "
          f"flagged={len(res['flagged_for_human'])}  -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        failures.append("no_improvement")

    if failures:
        print(f"\nFAILED: {', '.join(failures)}")
        return 1
    print("\nAll loop scenarios passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
