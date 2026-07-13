"""Bulk-ingest reading materials into LangGraph memory, course-wise.

    python -m backend.ingestion.cli --tree reading_materials/ \
        [--curriculum Gen-AI-Course-Curriculum.xlsx] [--dry-run] \
        [--skip-glob '*code-reference*,*packages*']

Walks `<tree>/<course>/<file>.md`, derives course (dir) and session (filename), parses each
file into heading-aware chunks, and writes them to the store under ("content", course, session)
plus the session's outcomes. Seeds the rubric on first run. `--dry-run` reports counts only.
"""
from __future__ import annotations

import argparse
import fnmatch
import logging
from pathlib import Path

from backend.ingestion.curriculum import parse_curriculum
from backend.ingestion.parse import chunk_markdown, derive_outcomes, extract_title, slugify
from backend.settings import settings


def _iter_md(tree: Path, skip_globs: list[str]):
    for course_dir in sorted(p for p in tree.iterdir() if p.is_dir()):
        course = slugify(course_dir.name)
        for md in sorted(course_dir.rglob("*.md")):
            if any(fnmatch.fnmatch(md.name, g) for g in skip_globs):
                continue
            yield course, md


def _chunk(text: str):
    return chunk_markdown(
        text,
        target=settings.chunk_target,
        max_=settings.chunk_max,
        overlap=settings.chunk_overlap,
    )


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    ap = argparse.ArgumentParser(description="Ingest reading materials into LangGraph memory.")
    ap.add_argument("--tree", required=True, help="root dir: <tree>/<course>/<file>.md")
    ap.add_argument("--curriculum", help="optional Gen-AI-Course-Curriculum.xlsx for enrichment")
    ap.add_argument("--dry-run", action="store_true", help="report counts, write nothing")
    ap.add_argument("--skip-glob", default="", help="comma-separated filename globs to skip")
    ap.add_argument("--replace", action="store_true",
                    help="clear each session's existing chunks before re-ingesting (clean replace; "
                         "default appends, leaving orphan chunks from removed content)")
    args = ap.parse_args(argv)

    tree = Path(args.tree)
    if not tree.is_dir():
        ap.error(f"--tree not a directory: {tree}")
    skip = [g.strip() for g in args.skip_glob.split(",") if g.strip()]
    curriculum = parse_curriculum(args.curriculum) if args.curriculum else {}
    files = list(_iter_md(tree, skip))

    if args.dry_run:
        per_course: dict[str, dict[str, int]] = {}
        total = 0
        for course, md in files:
            chunks = _chunk(md.read_text(encoding="utf-8"))
            agg = per_course.setdefault(course, {"sessions": 0, "chunks": 0})
            agg["sessions"] += 1
            agg["chunks"] += len(chunks)
            total += len(chunks)
        print(f"DRY RUN — {len(per_course)} courses, {len(files)} sessions, {total} chunks")
        for course, agg in per_course.items():
            print(f"  {course}: {agg['sessions']} sessions, {agg['chunks']} chunks")
        return 0

    # Imported here so --dry-run needs no DB/embedding config.
    from backend.memory import (
        clear_session_content, open_store, put_chunk, put_outcomes, put_source, seed_rubric_if_empty,
    )

    written = skipped = skipped_sessions = 0
    with open_store() as store:
        seeded = seed_rubric_if_empty(store)
        print(f"rubric: {'seeded ' + str(seeded) if seeded else 'already present'}")
        for course, md in files:
            text = md.read_text(encoding="utf-8")
            session = slugify(md.stem)
            enr = curriculum.get((course, session))
            if enr:
                session_title, module, outcomes, conf = (
                    enr["session_title"], enr["module"], enr["outcomes"], "given",
                )
            else:
                session_title = extract_title(text, md.stem)
                module, outcomes, conf = "", derive_outcomes(text), "derived"

            chunks = _chunk(text)
            # Clear FIRST under --replace so a file edited down to 0 chunks still purges its stale
            # content (rather than leaving orphans) — --replace must always make the store match the file.
            if args.replace:
                clear_session_content(store, course, session)
            if not chunks:
                # An empty / heading-only file would otherwise create a session with 0 content but
                # with outcomes metadata — it lists in the UI yet generation has nothing to ground on.
                logging.warning("skipping %s/%s — 0 chunks (empty or heading-only markdown)", course, session)
                skipped_sessions += 1
                continue
            for ch in chunks:
                if put_chunk(
                    store, course, session,
                    text=ch.text, chunk_index=ch.chunk_index,
                    heading_path=ch.heading_path, token_count=ch.token_count,
                    session_title=session_title, module=module,
                ):
                    written += 1
                else:
                    skipped += 1
            put_outcomes(
                store, course, session,
                session_title=session_title, module=module,
                outcomes=outcomes, confidence=conf,
            )
            put_source(
                store, course, session,
                text=text, session_title=session_title, module=module,
            )
            print(f"  {course}/{session}: {len(chunks)} chunks ({conf})")
    tail = f", {skipped_sessions} session(s) skipped (0 chunks)" if skipped_sessions else ""
    print(f"done — {written} chunks written, {skipped} already present{tail}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
