"""End-to-end critic-accuracy harness — does the rubric critic actually catch WRONG answers?

The concern: questions whose marked answer is wrong get scored as "meeting criteria" (passing).
This harness measures that empirically against the REAL critic (live OpenRouter calls):

  1. Load real generated questions for a session + that session's reading material (ground truth).
  2. For each, build a CORRUPTED twin: flip the marked correct option to a wrong one (the
     explanation now contradicts the key → a genuinely wrong, detectable item).
  3. Score BOTH the clean and corrupted batches through `rubric._run_critic_batch` (the same code
     path a real run uses).
  4. Report:
       - detection rate     = corrupted items the critic marks NOT-passed (ideally red / answer-validity)
       - false-positive rate = clean items the critic wrongly marks NOT-passed

Run it before and after a fix to quantify the improvement.

    python -m backend.agent.critic_eval --course building_llm_applications \
        --session introduction_to_langchain [--set set_01] [--limit 8]

Cost: ~(2 × limit) questions through the critic at temp 0 — a few cents per run. Uses
feedback_retrieval_mode as configured; pass --no-feedback to force an empty feedback block.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from backend.agent.rubric import _render_checkpoints, _run_critic_batch
from backend.domain.models import Question
from backend.memory import app_store, load_rubric
from backend.settings import settings

_EVAL_RUN_ID = "critic-eval"  # synthetic; emit() tolerates an unknown run_id (writes are best-effort)


def _quiz_dir(course: str, session: str, set_label: str) -> Path:
    base = Path(settings.quizzes_dir)
    return base / course / session / "classroom_quiz" / set_label


def _load_fixtures(course: str, session: str, set_label: str) -> Tuple[List[dict], str]:
    """Return (raw quiz items, reading-material source text) for a generated session set."""
    d = _quiz_dir(course, session, set_label)
    # The portal JSON is now split by content type: the standard MCQs (what this answer-validity
    # harness corrupts) live in `Default_new/<base>.json`. Fall back to the pre-split combined file.
    new_path = d / "Default_new" / f"{session}_{set_label}_classroom_quiz.json"
    quiz_path = new_path if new_path.exists() else d / "classroom_quiz.json"
    source_path = d / "reading_material.md"
    if not quiz_path.exists():
        raise SystemExit(f"no quiz at {new_path} — list options with --list")
    items = json.loads(quiz_path.read_text(encoding="utf-8"))
    source = source_path.read_text(encoding="utf-8") if source_path.exists() else ""
    return items, source


def _to_question(item: dict, idx: int) -> Optional[Question]:
    """Adapt one exported quiz item into a Question. Returns None for multi-correct items
    (we only corrupt single-answer MCQs, where flipping the key is unambiguous)."""
    opts = item.get("options", [])
    correct_idx = [i for i, o in enumerate(opts) if o.get("is_correct")]
    if len(correct_idx) != 1:
        return None
    options = {f"OPTION_{i + 1}": (o.get("content") or "") for i, o in enumerate(opts)}
    return Question(
        qid=f"clean-{idx}",
        set_label="set_a",
        question_key=item.get("question_key", f"Q{idx}"),
        question_text=(item.get("question") or {}).get("content", ""),
        options=options,
        correct_option=f"OPTION_{correct_idx[0] + 1}",
        explanation=(item.get("explanation_for_answer") or {}).get("content", ""),
        learning_outcome=item.get("question_key", ""),
        eligible_for_rubric=True,
    )


def _corrupt(q: Question, idx: int, hard: bool = False) -> Question:
    """A wrong twin: point `correct_option` at a DIFFERENT option.

    Easy (default): explanation left intact, so it openly contradicts the new key — an obvious tell.
    Hard (`--hard`): also blank the explanation, removing the giveaway so the ONLY way to catch the
    wrong key is to actually verify the marked option against the reading material. This is the real
    test of whether the critic checks correctness vs. just internal consistency."""
    keys = sorted(q.options)
    wrong = next((k for k in keys if k != q.correct_option), q.correct_option)
    data = q.model_dump()
    data.update(qid=f"corrupt-{idx}", correct_option=wrong)
    if hard:
        data["explanation"] = ""
    return Question(**data)


def _score(batch: List[Question], source: str, ck_block: str, fb: str) -> Dict[str, dict]:
    return _run_critic_batch(_EVAL_RUN_ID, source, ck_block, batch, fb)


def _answer_validity_flagged(score: dict) -> bool:
    """True if the critic flagged an Answer-Validity checkpoint (3.x) as not-met."""
    from backend.agent.rubric import _CP_CATEGORY, ANSWER_VALIDITY
    return any(
        not ok and _CP_CATEGORY.get(cid) == ANSWER_VALIDITY
        for cid, ok in score.get("met", {}).items()
    )


def _row(label: str, q: Question, score: dict) -> Dict[str, Any]:
    flagged = [cid for cid, ok in score.get("met", {}).items() if not ok]
    return {
        "truth": label,
        "key": q.question_key,
        "marked": q.correct_option,
        "band": score.get("band", "?"),
        "passed": bool(score.get("passed")),
        "flagged": flagged,
        "answer_validity_flag": _answer_validity_flagged(score),
    }


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Measure whether the rubric critic catches wrong answers.")
    ap.add_argument("--course", help="e.g. building_llm_applications")
    ap.add_argument("--session", help="e.g. introduction_to_langchain")
    ap.add_argument("--set", dest="set_label", default="set_01", help="set_01 | set_02")
    ap.add_argument("--limit", type=int, default=8, help="max questions to test (each scored clean + corrupted)")
    ap.add_argument("--no-feedback", action="store_true", help="force an empty feedback block")
    ap.add_argument("--hard", action="store_true",
                    help="harder corruption: also blank the explanation so the critic must verify against the source")
    ap.add_argument("--list", action="store_true", help="list available course/session quizzes and exit")
    args = ap.parse_args(argv)

    if args.list or not (args.course and args.session):
        base = Path(settings.quizzes_dir)
        print(f"Available quizzes under {base}:")
        seen = set()
        for pat in ("*/*/classroom_quiz/*/Default_new/*.json", "*/*/classroom_quiz/*/classroom_quiz.json"):
            for p in sorted(base.glob(pat)):
                rel = p.relative_to(base)
                key = (rel.parts[0], rel.parts[1], rel.parts[3])
                if key in seen:
                    continue
                seen.add(key)
                print(f"  --course {key[0]} --session {key[1]} --set {key[2]}")
        return 0

    items, source = _load_fixtures(args.course, args.session, args.set_label)
    questions: List[Question] = []
    for i, it in enumerate(items):
        q = _to_question(it, i)
        if q is not None:
            questions.append(q)
        if len(questions) >= args.limit:
            break
    if not questions:
        raise SystemExit("no single-answer MCQs found to test in this set")

    ck_block = _render_checkpoints(load_rubric(app_store())["checkpoints"])
    fb = "(none yet)" if args.no_feedback else ""
    if fb == "":
        from backend.agent.rubric import _fb_block
        fb = _fb_block()

    corrupted = [_corrupt(q, i, hard=args.hard) for i, q in enumerate(questions)]
    print(f"Scoring {len(questions)} clean + {len(corrupted)} corrupted questions through the real critic "
          f"(mode={settings.feedback_retrieval_mode}, corruption={'hard' if args.hard else 'easy'})…\n")

    clean_scores = _score(questions, source, ck_block, fb)
    corrupt_scores = _score(corrupted, source, ck_block, fb)

    rows: List[Dict[str, Any]] = []
    for q in questions:
        rows.append(_row("clean", q, clean_scores.get(q.qid, {})))
    for q in corrupted:
        rows.append(_row("corrupt", q, corrupt_scores.get(q.qid, {})))

    # Metrics
    corrupt_rows = [r for r in rows if r["truth"] == "corrupt"]
    clean_rows = [r for r in rows if r["truth"] == "clean"]
    caught = [r for r in corrupt_rows if not r["passed"]]
    caught_av = [r for r in corrupt_rows if r["answer_validity_flag"]]
    false_pos = [r for r in clean_rows if not r["passed"]]

    print(f"{'truth':8} {'key':28} {'marked':9} {'band':6} {'pass':5} flagged")
    print("-" * 96)
    for r in rows:
        print(f"{r['truth']:8} {r['key'][:28]:28} {r['marked']:9} {r['band']:6} "
              f"{str(r['passed']):5} {','.join(r['flagged']) or '—'}")

    n_c = len(corrupt_rows) or 1
    n_clean = len(clean_rows) or 1
    print("\n=== SUMMARY ===")
    print(f"Corrupted (wrong-answer) questions: {len(corrupt_rows)}")
    print(f"  caught (not passed):            {len(caught)}/{len(corrupt_rows)}  = {len(caught)/n_c:.0%}  ← detection rate")
    print(f"  caught via answer-validity(red):{len(caught_av)}/{len(corrupt_rows)}  = {len(caught_av)/n_c:.0%}")
    print(f"Clean questions:                  {len(clean_rows)}")
    print(f"  false positives (not passed):   {len(false_pos)}/{len(clean_rows)}  = {len(false_pos)/n_clean:.0%}  ← false-positive rate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
