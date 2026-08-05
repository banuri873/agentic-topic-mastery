"""Additive-only backfill of `catalog_question_assets`.

The final full imports ran with `--skip-assets`, so the 47 MB of rescued coding
assets sit on disk (`gen-ai-course-data/code-assets/`) but their DB rows were
never written. This script re-parses the export, re-fetches the assets (reusing
files already on disk), and writes ONLY the asset rows via
`INSERT ... ON CONFLICT DO NOTHING`. It performs no DELETE and touches no other
catalog table and no Layer-B (KV store) data.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from psycopg.types.json import Jsonb  # noqa: F401  (kept parallel to importer)

from backend.catalog.code_assets import DEFAULT_ASSET_DIR
from backend.catalog.importer import (
    DEFAULT_DATA_DIR, SEQUENCE_FILENAME, apply_prod_sequence, collect_assets,
)
from backend.catalog.parse_export import parse_export_file
from backend.catalog.prod_sequence import parse_prod_sequence
from backend.catalog.transcripts import quiet_http_logging
from backend.db import connect as db_connect


def _now() -> datetime:
    return datetime.now(timezone.utc)


def main() -> int:
    quiet_http_logging()
    data_dir = DEFAULT_DATA_DIR
    asset_dir = DEFAULT_ASSET_DIR
    sequence = parse_prod_sequence(data_dir / SEQUENCE_FILENAME)

    total_inserted = 0
    for path in sorted(data_dir.glob("*.json")):
        for parsed in parse_export_file(path):
            apply_prod_sequence(parsed, sequence)
            assets, warnings = collect_assets([path], parsed, asset_dir)
            for w in warnings:
                print(f"  WARNING {parsed.course.course_slug}: {w}")
            if not assets:
                print(f"{parsed.course.course_slug}: no assets")
                continue
            with db_connect() as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT count(*) FROM catalog_question_assets")
                    before = cur.fetchone()[0]
                    cur.executemany(
                        """INSERT INTO catalog_question_assets (question_id, unit_id, asset_type,
                               source_url, file_name, local_path, text, byte_size, sha256,
                               content_type, fetch_status, fetched_at)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                           ON CONFLICT (question_id, asset_type, source_url) DO NOTHING""",
                        [(a.question_id, a.unit_id, a.asset_type, a.source_url, a.file_name,
                          a.local_path, a.text, a.byte_size, a.sha256, a.content_type,
                          a.fetch_status, _now() if a.fetch_status == "ok" else None)
                         for a in assets],
                    )
                    cur.execute("SELECT count(*) FROM catalog_question_assets")
                    after = cur.fetchone()[0]
                conn.commit()
            inserted = after - before
            total_inserted += inserted
            print(f"{parsed.course.course_slug}: fetched={len(assets)} inserted={inserted} "
                  f"(table now {after})")
    print(f"TOTAL inserted this run: {total_inserted}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
