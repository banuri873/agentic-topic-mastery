"""One-time backfill: embed the reading-material chunks already in the store (Phase 2, Step 1).

Content chunks in `("content", course, session)` were written with `embed=False` (no vector), because
nothing read them. Phase 2's prerequisite Corrective-RAG needs to semantically search a prior session's
chunks, so every existing chunk must get an embedding. This re-`put`s each chunk verbatim (same key,
same value) with `index=["text"]` — no data change, only the vector is added. Mirrors
`backend/memory.py:backfill_feedback_embeddings`.

Idempotent and safe to re-run. Per-chunk embedding errors are counted, not raised, so a flaky endpoint
yields a partial (still-correct) backfill you can simply re-run.

    python -m backend.catalog.backfill_content_embeddings --dry-run   # count what would embed
    python -m backend.catalog.backfill_content_embeddings             # embed for real
"""
from __future__ import annotations

import argparse

from backend.db import connect
from backend.memory import open_store


def _content_namespaces() -> list[tuple[str, str, str]]:
    """Every ('content', course, session) namespace currently in the store."""
    with connect() as c:
        cur = c.cursor()
        cur.execute("SELECT DISTINCT prefix FROM store WHERE prefix LIKE 'content.%' ORDER BY prefix")
        rows = [r[0] for r in cur.fetchall()]
    ns = []
    for prefix in rows:
        parts = prefix.split(".")
        if len(parts) == 3:                      # content.<course>.<session>
            ns.append(tuple(parts))
    return ns


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="count chunks, embed nothing")
    args = ap.parse_args()

    namespaces = _content_namespaces()
    print(f"content namespaces (sessions): {len(namespaces)}")

    stats = {"sessions": 0, "scanned": 0, "reembedded": 0, "errors": 0}
    with open_store() as store:
        for ns in namespaces:
            stats["sessions"] += 1
            items = [it for it in store.search(ns, limit=1000) if tuple(it.namespace) == ns]
            for it in items:
                stats["scanned"] += 1
                if not (it.value or {}).get("text"):
                    continue
                if args.dry_run:
                    stats["reembedded"] += 1
                    continue
                try:
                    store.put(ns, it.key, dict(it.value), index=["text"])   # re-put → adds the vector
                    stats["reembedded"] += 1
                except Exception:
                    stats["errors"] += 1
            if stats["sessions"] % 10 == 0:
                print(f"  …{stats['sessions']}/{len(namespaces)} sessions, {stats['reembedded']} chunks")

    print(f"\n{'DRY-RUN ' if args.dry_run else ''}done: "
          f"{stats['scanned']} chunks scanned, {stats['reembedded']} embedded, {stats['errors']} errors")


if __name__ == "__main__":
    main()
