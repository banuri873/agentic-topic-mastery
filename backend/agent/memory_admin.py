"""Maintenance CLI for the learned feedback memory — both operations NON-destructive.

    # embed existing rules so semantic/hybrid retrieval can find them (run once after enabling)
    python -m backend.agent.memory_admin backfill [--dry-run]

    # fold paraphrase-duplicates onto a canonical (sum hit_counts, record aliases, mark
    # the rest superseded — they STAY in the store, just skipped at read time)
    python -m backend.agent.memory_admin fold [--category "Correct Answer Validity"] [--dry-run]

Neither command deletes any feedback row. `--dry-run` reports what *would* happen. Uses the
context-managed `open_store()` (same as ingestion) so the pool closes cleanly on exit.
"""
from __future__ import annotations

import argparse
import json
import logging

from backend.memory import backfill_feedback_embeddings, fold_duplicate_rules, open_store


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    ap = argparse.ArgumentParser(description="Non-destructive feedback-memory maintenance.")
    sub = ap.add_subparsers(dest="command", required=True)

    p_back = sub.add_parser("backfill", help="re-embed feedback rules so they're semantically searchable")
    p_back.add_argument("--dry-run", action="store_true", help="report counts, write nothing")

    p_fold = sub.add_parser("fold", help="merge paraphrase-duplicates onto a canonical (no deletion)")
    p_fold.add_argument("--category", default=None, help="restrict to one rubric category")
    p_fold.add_argument("--dry-run", action="store_true", help="show proposed folds, write nothing")

    args = ap.parse_args(argv)
    with open_store() as store:
        if args.command == "backfill":
            result = backfill_feedback_embeddings(store, dry_run=args.dry_run)
        else:  # fold
            result = fold_duplicate_rules(store, dry_run=args.dry_run, category=args.category)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
