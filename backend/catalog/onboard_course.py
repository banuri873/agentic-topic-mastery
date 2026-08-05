"""Onboard a course for prerequisite-aware generation (Phase 2, Step 5) — one command each side of
the human xlsx-verification gate.

`onboard` runs everything up to the sheet, then STOPS for you to verify it; after you approve the xlsx,
run `python -m backend.catalog.ingest_prereqs` to load it into the store.

    python -m backend.catalog.onboard_course            # import + embed + build/enrich/review → stop
    python -m backend.catalog.onboard_course --skip-import   # sheet steps only (content already imported)

Pipeline:
  1. `catalog.importer`            — write catalog + reading-material chunks (chunks embed on write now)
  2. `catalog.build_prereq_sheet`  — draft the prerequisite sheet from the DB
  3. `catalog.enrich_prereq_sheet` — ground Tools/Takeaways against the source
  4. `catalog.review_prereqs --apply`        — CRAG-grade the prerequisite links (drop wrong / add missing)
  5. `catalog.review_prereqs --reformat-only`— clean presentation
  → verify `gen-ai-course-data/course-prerequisites.xlsx`, then run `ingest_prereqs`.

Note: steps 2–5 regenerate the WHOLE sheet (all courses). Run this when onboarding a new course, not
after you've hand-verified an existing sheet.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys

STEPS = [
    ("import catalog + embed chunks", ["-m", "backend.catalog.importer"]),
    ("build prerequisite sheet", ["-m", "backend.catalog.build_prereq_sheet"]),
    ("enrich tools/takeaways", ["-m", "backend.catalog.enrich_prereq_sheet"]),
    ("CRAG-review prerequisites", ["-m", "backend.catalog.review_prereqs", "--apply"]),
    ("clean presentation", ["-m", "backend.catalog.review_prereqs", "--reformat-only"]),
]


def main() -> None:
    ap = argparse.ArgumentParser(description="Onboard a course up to the prerequisite-sheet gate.")
    ap.add_argument("--skip-import", action="store_true", help="skip step 1 (content already imported)")
    args = ap.parse_args()

    env = dict(os.environ)
    env.setdefault("PYTHONPATH", ".")
    env.setdefault("LLM_PROVIDER", "openrouter")   # steps 3–4 need generation; proxy may be down

    steps = STEPS[1:] if args.skip_import else STEPS
    for i, (label, cmd) in enumerate(steps, start=1):
        print(f"\n=== [{i}/{len(steps)}] {label} ===", flush=True)
        rc = subprocess.run([sys.executable, *cmd], env=env).returncode
        if rc != 0:
            print(f"✗ step failed ({label}); aborting.", file=sys.stderr)
            sys.exit(rc)

    print("\n✅ sheet ready → gen-ai-course-data/course-prerequisites.xlsx")
    print("   VERIFY it, then load it into the store with:")
    print("     python -m backend.catalog.ingest_prereqs")


if __name__ == "__main__":
    main()
