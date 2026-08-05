"""Apply the reviewer's findings to `course-prerequisites.xlsx` IN PLACE (Phase 1 cleanup).

An independent LLM reviewer (see plan) audited the sheet's Key Takeaways + Tools against each
session's DB reading material. This script re-runs that audit and applies the corrections to the
**Tools** and **Key Takeaways** columns only — the Prerequisites / Why / Outline / Session columns
are left untouched, so any manual prerequisite verification is preserved.

Corrections, all grounded in the DB `source` text (objective, not guesswork):
  * REMOVE hallucinated tools — a listed tool whose name does not appear anywhere in the source.
  * ADD missing tools — tools the reviewer found that DO appear literally in the source and are not
    generic Python-stdlib / language noise (denylist below) and are not already listed.
  * ADD coverage-gap takeaways — important concepts the reviewer found in the source but missing
    from the row (capped so a row holds at most MAX_TAKEAWAYS).

Read-only on the DB. Writes only the xlsx (in place). Idempotent-ish: re-running re-audits and
converges. Use --dry-run to preview the change log without writing.

    python -m backend.catalog.enrich_prereq_sheet --dry-run     # preview every add/remove
    python -m backend.catalog.enrich_prereq_sheet               # apply in place
"""
from __future__ import annotations

import argparse
import re
from typing import List

import openpyxl
from pydantic import BaseModel, Field

from backend.agent.concurrency import pmap
from backend.agent.llm import get_critic_llm
from backend.db import connect
from backend.memory import get_source, open_store

COURSE_ORDER = [
    ("intro_to_generative_ai", "Intro to Generative AI"),
    ("building_llm_applications", "Building LLM Applications"),
    ("ai_for_finance", "AI for Finance"),
]
XLSX = "gen-ai-course-data/course-prerequisites.xlsx"
MAX_TAKEAWAYS = 9          # 6 original + up to 3 coverage-gap additions

# Generic Python stdlib modules + bare language primitives the reviewer over-eagerly flags as
# "tools". These are not products/libraries a learner would list, so we never ADD them.
NOISE = {
    "os", "sys", "json", "base64", "re", "math", "time", "io", "typing", "pathlib", "collections",
    "logging", "subprocess", "urllib", "random", "itertools", "functools", "datetime", "tempfile",
    "requests", "pip", "userdata", "invoke", "command", "map", "evaluate", "print", "open",
}


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _clean_tool(raw: str) -> str:
    """Strip trailing parenthetical notes: 'langsmith (pip package)' -> 'langsmith'."""
    return re.sub(r"\s*\(.*?\)\s*$", "", (raw or "").strip()).strip()


def _items(cell_value) -> List[str]:
    return [ln.strip().lstrip("•").strip() for ln in (cell_value or "").splitlines() if ln.strip()]


class Audit(BaseModel):
    tools_hallucinated: List[str] = Field(default_factory=list)
    missing_tools: List[str] = Field(default_factory=list)
    missing_takeaways: List[str] = Field(default_factory=list)


_SYS = ("You audit auto-generated study-guide metadata against the SOURCE reading material (the only "
        "ground truth). Never use outside knowledge.")


def _audit(text: str, takeaways: List[str], tools: List[str]) -> Audit | None:
    prompt = (
        'SOURCE (ground truth):\n"""\n' + text[:24000] + '\n"""\n\n'
        "GENERATED KEY_TAKEAWAYS:\n" + "\n".join(f"- {t}" for t in takeaways) + "\n\n"
        "GENERATED TOOLS:\n" + "\n".join(f"- {t}" for t in tools) + "\n\n"
        "Return the audit. tools_hallucinated = listed tools NOT mentioned/used in the SOURCE (strict). "
        "missing_tools = named tools/libraries/products/APIs clearly used in the SOURCE but not listed "
        "(exclude generic Python stdlib like os/json/requests). missing_takeaways = up to 3 important "
        "concepts taught in the SOURCE but missing from the takeaways. Base ONLY on the SOURCE."
    )
    try:
        return get_critic_llm().with_structured_output(Audit).invoke(
            [{"role": "system", "content": _SYS}, {"role": "user", "content": prompt}]
        )
    except Exception:
        return None


def _load_catalog():
    cat = {}
    with connect() as c:
        cur = c.cursor()
        for slug_c, _name in COURSE_ORDER:
            cur.execute(
                """SELECT s.session_slug, s.display_title FROM catalog_sessions s
                   JOIN catalog_topics t ON s.topic_id = t.topic_id
                   JOIN catalog_courses co ON t.course_id = co.course_id
                   WHERE co.course_slug = %s ORDER BY t.topic_order, s.seq_order""",
                (slug_c,),
            )
            cat[slug_c] = cur.fetchall()
    return cat


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    cat = _load_catalog()
    wb = openpyxl.load_workbook(XLSX)

    # Gather every row's current data + source text.
    jobs = []
    with open_store() as store:
        for slug_c, name in COURSE_ORDER:
            ws = wb[name]
            for i, (slug, title) in enumerate(cat[slug_c]):
                r = i + 2
                takeaways = _items(ws.cell(row=r, column=3).value)
                tools = _items(ws.cell(row=r, column=5).value)
                text = ((get_source(store, slug_c, slug) or {}).get("text", "") or "")
                jobs.append((name, r, title, text, takeaways, tools))

    def run(job):
        name, r, title, text, takeaways, tools = job
        if len(text) < 1000:
            return (job, None)
        return (job, _audit(text, takeaways, tools))

    results = pmap(run, jobs, max_workers=4)

    total_removed = total_added_tools = total_added_tk = 0
    for (name, r, title, text, takeaways, tools), audit in results:
        if audit is None:
            continue
        src = _norm(text)

        # REMOVE hallucinated tools (confirmed absent from source).
        removed = [t for t in tools if _norm(_clean_tool(t)) not in src
                   and _norm(_clean_tool(t)) in {_norm(x) for x in audit.tools_hallucinated}]
        tools_kept = [t for t in tools if t not in removed]

        # ADD missing tools that are literally in the source and not noise / not already present.
        have = {_norm(_clean_tool(t)) for t in tools_kept}
        added_tools = []
        for raw in audit.missing_tools:
            name_c = _clean_tool(raw)
            n = _norm(name_c)
            if not n or n in NOISE or n in have or n not in src:
                continue
            added_tools.append(name_c)
            have.add(n)

        # ADD coverage-gap takeaways (trust judge; concepts aren't substring-checkable), up to cap.
        have_tk = {_norm(t) for t in takeaways}
        added_tk = []
        for raw in audit.missing_takeaways:
            t = raw.strip()
            if _norm(t) and _norm(t) not in have_tk and len(takeaways) + len(added_tk) < MAX_TAKEAWAYS:
                added_tk.append(t)
                have_tk.add(_norm(t))

        if not (removed or added_tools or added_tk):
            continue
        total_removed += len(removed)
        total_added_tools += len(added_tools)
        total_added_tk += len(added_tk)
        print(f"[{name}] {title}")
        if removed:      print(f"    - remove tools : {removed}")
        if added_tools:  print(f"    + add tools    : {added_tools}")
        if added_tk:     print(f"    + add takeaways: {added_tk}")

        if not args.dry_run:
            new_tools = tools_kept + added_tools
            new_tk = takeaways + added_tk
            wb[name].cell(row=r, column=5).value = "\n".join(f"• {t}" for t in new_tools)
            wb[name].cell(row=r, column=3).value = "\n".join(f"• {t}" for t in new_tk)

    print(f"\nSUMMARY: -{total_removed} tools, +{total_added_tools} tools, +{total_added_tk} takeaways")
    if args.dry_run:
        print("(dry-run — xlsx NOT written)")
    else:
        wb.save(XLSX)
        print(f"✅ saved {XLSX}")


if __name__ == "__main__":
    main()
