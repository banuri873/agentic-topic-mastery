"""Scoring — strict, binary, transparent. No 1–5 scale, no "normalized", no "critical".

Each checkpoint is met (1) or not (0). Points still roll up by category (for diagnosis — to show
*what* failed), but the gate is all-or-nothing: a question/set PASSES only when **every applicable
checkpoint is met** → GREEN; any miss → RED. No minimums, no AMBER. See 04-evaluation-rubric.md.
"""
from __future__ import annotations

from typing import Literal

from backend.domain.rubric_seed import CHECKPOINTS, category_max, checkpoint_applies

Band = Literal["green", "red"]


def score_question(met: dict[str, bool], scope: str = "per_question",
                   question_type: str | None = None) -> dict:
    """Score one question (scope='per_question') or the finished set (scope='per_set').

    `met` maps checkpoint_id -> bool for the applicable checkpoints. `question_type` (Feature 7)
    restricts scoring to the checkpoints that APPLY to that type: a text question never sees the
    code-scoped 6.x checkpoints, so its max stays 25 and behaviour is unchanged; a code question
    additionally requires its applicable 6.x checkpoints. Returns the per-category point breakdown,
    totals, pass (= EVERY applicable checkpoint met), and the band (green if pass else red).
    """
    cmax = category_max(scope, question_type)
    points: dict[str, int] = {cat: 0 for cat in cmax}
    for c in CHECKPOINTS:
        if c.scope == scope and checkpoint_applies(c, question_type) and met.get(c.id):
            points[c.category] += 1

    passed = all(points[cat] == cmax[cat] for cat in cmax)   # strict: every applicable checkpoint met
    band: Band = "green" if passed else "red"

    return {
        "scope": scope,
        "category_points": points,
        "category_max": cmax,
        "category_min": dict(cmax),     # "required" == full count (every checkpoint must be met)
        "points": sum(points.values()),
        "max_points": sum(cmax.values()),
        "pass": passed,
        "band": band,
    }


if __name__ == "__main__":  # unit checks for the strict pass/fail logic
    all_q = [c.id for c in CHECKPOINTS if c.scope == "per_question"]
    allmet = {cid: True for cid in all_q}

    green = score_question(allmet)
    assert green["pass"] and green["band"] == "green", green
    assert green["points"] == 25 and green["max_points"] == 25, green

    red = score_question({**allmet, "3.1": False})           # answer-validity miss → red
    assert not red["pass"] and red["band"] == "red", red

    one_miss = score_question({**allmet, "2.1": False})      # a SINGLE non-answer-validity miss → red now
    assert not one_miss["pass"] and one_miss["band"] == "red", one_miss

    setmet = {c.id: True for c in CHECKPOINTS if c.scope == "per_set"}
    sgreen = score_question(setmet, scope="per_set")
    assert sgreen["pass"] and sgreen["max_points"] == 5, sgreen
    sred = score_question({**setmet, "4.1": False}, scope="per_set")
    assert not sred["pass"] and sred["band"] == "red", sred

    # Feature 7 — code-scoped checkpoints (6.x). A TEXT question is unaffected: the 6.x are not
    # applicable, so its max stays 25 even when they're all marked met.
    text_with_code_met = score_question({**allmet, "6.1": True, "6.2": True})
    assert text_with_code_met["max_points"] == 25, text_with_code_met
    assert "Code Question Quality" not in text_with_code_met["category_points"], text_with_code_met

    # A CODE_ANALYSIS_MULTIPLE_CHOICE question gains the applicable 6.x (6.1, 6.2, 6.5) → max 28.
    all_code_ids = [c.id for c in CHECKPOINTS
                    if c.scope == "per_question" and checkpoint_applies(c, "CODE_ANALYSIS_MULTIPLE_CHOICE")]
    code_allmet = {cid: True for cid in all_code_ids}
    code_green = score_question(code_allmet, question_type="CODE_ANALYSIS_MULTIPLE_CHOICE")
    assert code_green["pass"] and code_green["max_points"] == 28, code_green
    code_red = score_question({**code_allmet, "6.2": False}, question_type="CODE_ANALYSIS_MULTIPLE_CHOICE")
    assert not code_red["pass"] and code_red["band"] == "red", code_red

    print("scoring OK — strict binary green/red + set scope + code-scoped 6.x verified")
    print("green:", green["category_points"])
    print("one-miss → red:", one_miss["category_points"])
    print("code-MC green:", code_green["category_points"])
