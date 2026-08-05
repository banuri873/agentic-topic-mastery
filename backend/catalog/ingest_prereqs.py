"""Ingest the human-verified prerequisite map (xlsx) into the store (Phase 2, Step 2).

Reads the approved `gen-ai-course-data/course-prerequisites.xlsx` and writes one
`("prerequisites", course, session)` item per session via `memory.put_prerequisites`. Each
prerequisite carries its `course_slug`, `session_slug`, `title`, the prerequisite session's curated
Key Takeaways, and the `why` line — everything the generator needs, no second lookup.

The xlsx (verified by the user) is the source of truth. Re-runnable / idempotent.

    python -m backend.catalog.ingest_prereqs --dry-run   # show what would be written
    python -m backend.catalog.ingest_prereqs             # write to the store
"""
from __future__ import annotations

import argparse

import openpyxl

from backend.catalog.review_prereqs import COURSES, _norm, _parse_prereqs
from backend.db import connect
from backend.memory import open_store, put_prerequisites

XLSX = "gen-ai-course-data/course-prerequisites.xlsx"


def _items(v) -> list[str]:
    return [ln.strip().lstrip("•").strip() for ln in (v or "").splitlines() if ln.strip()]


def _catalog_ordered() -> dict[str, list[tuple[str, str]]]:
    """course_slug → [(session_slug, display_title)] in production order (same order the sheet uses)."""
    out: dict[str, list[tuple[str, str]]] = {}
    with connect() as c:
        cur = c.cursor()
        for slug_c, _name in COURSES:
            cur.execute(
                """SELECT s.session_slug, s.display_title FROM catalog_sessions s
                   JOIN catalog_topics t ON s.topic_id = t.topic_id
                   JOIN catalog_courses co ON t.course_id = co.course_id
                   WHERE co.course_slug = %s ORDER BY t.topic_order, s.seq_order""",
                (slug_c,),
            )
            out[slug_c] = cur.fetchall()
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(XLSX)
    ordered = _catalog_ordered()
    # (course_slug, norm title) → session_slug, for resolving PREREQUISITE titles. Keep the FIRST
    # (earlier) session on a duplicate title, since a prerequisite is always an earlier session.
    title2slug: dict[tuple[str, str], str] = {}
    for slug_c, cat_rows in ordered.items():
        for sslug, title in cat_rows:
            title2slug.setdefault((slug_c, _norm(title)), sslug)

    # Global (course_slug, norm title) → that session's Key Takeaways, from all sheets.
    tk_by: dict[tuple[str, str], list[str]] = {}
    rows_by_course: dict[str, list] = {}
    for slug_c, name in COURSES:
        ws = wb[name]
        rows = []
        for r in range(2, ws.max_row + 1):
            title = (ws.cell(row=r, column=2).value or "").strip()
            tk_by[(slug_c, _norm(title))] = _items(ws.cell(row=r, column=3).value)
            rows.append((title, ws.cell(row=r, column=6).value or "", ws.cell(row=r, column=7).value or ""))
        rows_by_course[slug_c] = rows

    planned = []   # (course_slug, session_slug, title, prerequisites[])
    summary = {"written": 0, "with_prereqs": 0, "entry_points": 0, "links": 0, "unresolved": 0}
    for slug_c, name in COURSES:
        sheet_rows = rows_by_course[slug_c]
        cat_rows = ordered[slug_c]
        if len(sheet_rows) != len(cat_rows):
            print(f"⚠ {slug_c}: sheet has {len(sheet_rows)} rows, catalog {len(cat_rows)} — aligning by position")
        for idx, (title, pcell, whycell) in enumerate(sheet_rows):
            if idx >= len(cat_rows):
                break
            sslug, cat_title = cat_rows[idx]                     # positional alignment (robust to dup titles)
            if _norm(title) != _norm(cat_title):
                print(f"⚠ {slug_c} row {idx+1}: sheet '{title}' vs catalog '{cat_title}' — check ordering")
            links = _parse_prereqs(pcell, slug_c)               # [(prereq_title, prereq_course_slug)]
            why_lines = [ln.strip() for ln in (whycell or "").splitlines() if ln.strip()]
            prereqs = []
            for i, (ptitle, pslug) in enumerate(links):
                psession = title2slug.get((pslug, _norm(ptitle)))
                if not psession:
                    summary["unresolved"] += 1
                    continue
                prereqs.append({
                    "course_slug": pslug,
                    "session_slug": psession,
                    "title": ptitle,
                    "takeaways": tk_by.get((pslug, _norm(ptitle)), []),
                    "why": why_lines[i] if i < len(why_lines) else "",
                })
            planned.append((slug_c, sslug, title, prereqs))
            summary["written"] += 1
            summary["links"] += len(prereqs)
            summary["with_prereqs" if prereqs else "entry_points"] += 1

    if args.dry_run:
        for slug_c, sslug, title, prereqs in planned[:8]:
            print(f"{slug_c}/{sslug}  ({title})  ← {[p['title'] for p in prereqs]}")
        print("\nSUMMARY:", summary, "(dry-run — nothing written)")
        return

    with open_store() as store:
        for slug_c, sslug, _title, prereqs in planned:
            put_prerequisites(store, slug_c, sslug, prerequisites=prereqs)

    avg = round(summary["links"] / max(summary["with_prereqs"], 1), 1)
    print(f"✅ wrote {summary['written']} sessions | {summary['with_prereqs']} with prereqs "
          f"({avg} avg links) | {summary['entry_points']} entry-points | {summary['unresolved']} unresolved")


if __name__ == "__main__":
    main()
