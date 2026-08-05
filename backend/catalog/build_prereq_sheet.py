"""Build the course-prerequisites XLSX **from the live database** (Phase 1).

For every session (in production sequence, across all three courses) this produces one row:

    # | Session Title | Key Takeaways | Outline | Tools | Prerequisites | Why

The three columns that never existed in the portal export — Key Takeaways / Outline / Tools —
are DERIVED from the session's own assembled reading material (the `source` store namespace),
never from the stale curriculum spreadsheet:

  * Outline       — parsed deterministically from the markdown headings in the reading text.
  * Key Takeaways — an LLM (get_critic_llm, T=0) distils 4-6 concept-style takeaways from the text.
  * Tools         — the LLM lists the tools/products/libraries/APIs the session teaches.

Prerequisites are a *draft* for human verification: for each session we rank the sessions that
come EARLIER in the global sequence (same course earlier, or any session in an earlier course —
cross-course allowed) by embedding similarity of their "profile" (title + key takeaways), and keep
the top 1-3 above a floor. `Why` names what prior knowledge each prerequisite contributes. Weak
links are flagged with ⚠ for the reviewer to fix. Direct prerequisites only.

Read-only on the database. Writes exactly one file: gen-ai-course-data/course-prerequisites.xlsx.

Usage:
    python -m backend.catalog.build_prereq_sheet                 # full run, all 3 courses
    python -m backend.catalog.build_prereq_sheet --limit 3       # first 3 sessions/course (quick test)
    python -m backend.catalog.build_prereq_sheet --no-llm        # skip LLM (takeaways=outcomes, tools blank)
    python -m backend.catalog.build_prereq_sheet --dry-run       # compute + print, do not write the xlsx
"""
from __future__ import annotations

import argparse
import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path

from backend.agent.concurrency import pmap
from backend.agent.llm import get_critic_llm
from backend.db import connect
from backend.memory import embed_texts, get_source, open_store

# Course order = the order the courses are taught. Cross-course prerequisites may only point at a
# course that appears EARLIER in this list (GenAI is the foundation for LLM-Apps and Finance).
COURSE_ORDER: list[tuple[str, str]] = [
    ("intro_to_generative_ai", "Intro to Generative AI"),
    ("building_llm_applications", "Building LLM Applications"),
    ("ai_for_finance", "AI for Finance"),
]

FLOOR = 0.32        # below this similarity a prior session is not offered as a prerequisite
STRONG = 0.48       # at/above this the link is confident; below → flagged ⚠ for review
MAX_PREREQS = 3     # direct prerequisites only
COLUMNS = ["#", "Session Title", "Key Takeaways", "Outline", "Tools", "Prerequisites", "Why"]

_EXTRACT_SYS = (
    "You are a precise curriculum analyst. You read a lesson's reading material and extract a "
    "concise, syllabus-style summary. You never invent content that is not present in the text."
)


@dataclass
class Session:
    course_slug: str
    course_name: str
    num_in_course: int          # 1-based position within its course
    global_idx: int             # position in the full cross-course sequence
    slug: str
    title: str
    text: str = ""
    concept_tags: list[str] = field(default_factory=list)
    outcomes: list[str] = field(default_factory=list)
    key_takeaways: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    outline: str = ""
    prereqs: list[dict] = field(default_factory=list)   # [{title, course, weak, why, sim}]


# ── DB load (read-only) ──────────────────────────────────────────────────────────

def _load_sessions(limit: int | None, only_course: str | None) -> list[Session]:
    sessions: list[Session] = []
    gidx = 0
    with connect() as c, c.cursor() as cur:
        for course_slug, course_name in COURSE_ORDER:
            if only_course and course_slug != only_course:
                continue
            cur.execute(
                """
                SELECT s.session_id, s.session_slug, s.display_title
                  FROM catalog_sessions s
                  JOIN catalog_topics t  ON s.topic_id = t.topic_id
                  JOIN catalog_courses co ON t.course_id = co.course_id
                 WHERE co.course_slug = %s
                 ORDER BY t.topic_order, s.seq_order
                """,
                (course_slug,),
            )
            rows = cur.fetchall()
            if limit:
                rows = rows[:limit]
            for n, (session_id, slug, title) in enumerate(rows, start=1):
                cur.execute(
                    """
                    SELECT DISTINCT tg.value
                      FROM catalog_unit_concept_tags tg
                      JOIN catalog_units u ON tg.unit_id = u.unit_id
                     WHERE u.session_id = %s AND tg.kind = 'concept'
                    """,
                    (session_id,),
                )
                tags = [r[0] for r in cur.fetchall() if r[0]]
                gidx += 1
                sessions.append(Session(
                    course_slug=course_slug, course_name=course_name,
                    num_in_course=n, global_idx=gidx, slug=slug, title=title,
                    concept_tags=tags,
                ))
    return sessions


def _attach_source(sessions: list[Session]) -> None:
    with open_store() as store:
        for s in sessions:
            src = get_source(store, s.course_slug, s.slug)
            if src:
                s.text = src.get("text", "") or ""
                s.outcomes = src.get("outcomes", []) or []


# ── Derivations ──────────────────────────────────────────────────────────────────

def build_outline(text: str, max_lines: int = 45) -> str:
    """Heading tree from markdown. Handles '#', '##1.' and '###1.1' (no space after #)."""
    out: list[str] = []
    for line in text.splitlines():
        st = line.strip()
        if not st.startswith("#"):
            continue
        i = 0
        while i < len(st) and st[i] == "#":
            i += 1
        title = st[i:].strip()
        if not title:
            continue
        level = min(i, 4)
        out.append("  " * (level - 1) + title)
        if len(out) >= max_lines:
            break
    return "\n".join(out) if out else "(no headings in source)"


def _parse_json_obj(raw: str) -> dict | None:
    if not raw:
        return None
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?", "", raw).strip()
    raw = re.sub(r"```$", "", raw).strip()
    a, b = raw.find("{"), raw.rfind("}")
    if a == -1 or b == -1 or b <= a:
        return None
    try:
        return json.loads(raw[a : b + 1])
    except Exception:
        return None


# Generic Python stdlib modules + bare language primitives that are not "tools" a learner would list.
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


def _ground_tools(tools: list[str], text: str) -> list[str]:
    """Keep only tools whose name actually appears in the source (drops hallucinations) and are not
    generic stdlib/language noise — the same objective grounding the reviewer/enricher apply."""
    src = _norm(text)
    out, seen = [], set()
    for t in tools:
        name = _clean_tool(t)
        n = _norm(name)
        if not n or n in NOISE or n in seen or n not in src:
            continue
        out.append(name)
        seen.add(n)
    return out


def _extract_llm(text: str) -> dict:
    """One LLM call → {key_takeaways: [...], tools: [...]} from the reading material."""
    prompt = (
        "From the reading material below, return STRICT JSON with exactly two keys:\n"
        '  "key_takeaways": 4-8 short, syllabus-style concept phrases (NOT full sentences) naming '
        "the core things a learner should master here.\n"
        '  "tools": EVERY concrete tool / product / library / framework / API / model name the '
        "session explicitly teaches or uses (names only; [] if none). Exclude generic Python "
        "standard-library modules (os, json, re, requests, datetime, base64) and bare language keywords.\n"
        "Base everything ONLY on the text. Return only the JSON object.\n\n"
        "READING MATERIAL:\n\"\"\"\n" + text[:24000] + "\n\"\"\""
    )
    try:
        resp = get_critic_llm().invoke(
            [{"role": "system", "content": _EXTRACT_SYS}, {"role": "user", "content": prompt}]
        )
    except Exception as exc:                     # network/provider failure — surface it, don't hide it
        return {"key_takeaways": [], "tools": [], "ok": False, "error": str(exc)[:120]}
    obj = _parse_json_obj(getattr(resp, "content", "") or "")
    if not obj:
        return {"key_takeaways": [], "tools": [], "ok": False, "error": "unparseable JSON"}
    kt = [str(x).strip() for x in (obj.get("key_takeaways") or []) if str(x).strip()]
    tools = [str(x).strip() for x in (obj.get("tools") or []) if str(x).strip()]
    return {"key_takeaways": kt[:9], "tools": tools, "ok": True, "error": ""}


def _derive(sessions: list[Session], use_llm: bool) -> None:
    for s in sessions:
        s.outline = build_outline(s.text)

    if use_llm:
        with_text = [s for s in sessions if s.text]
        results = pmap(lambda s: _extract_llm(s.text), with_text, max_workers=4)
        failed = [(s, r) for s, r in zip(with_text, results) if not r.get("ok")]
        if failed and len(failed) == len(with_text):
            raise RuntimeError(
                f"All {len(failed)} LLM extractions failed (e.g. {failed[0][1].get('error')}). "
                "Check the provider — the proxy may be down; try LLM_PROVIDER=openrouter."
            )
        if failed:
            print(f"  ⚠ {len(failed)}/{len(with_text)} LLM extractions failed; using outcomes fallback for those")
        res_by_id = {id(s): r for s, r in zip(with_text, results)}
        for s in sessions:
            r = res_by_id.get(id(s), {"key_takeaways": [], "tools": []})
            s.key_takeaways = r.get("key_takeaways") or s.outcomes[:9]
            s.tools = _ground_tools(r.get("tools") or [], s.text)   # drop hallucinations + stdlib noise
    else:
        for s in sessions:
            s.key_takeaways = s.outcomes[:9]
            s.tools = []


# ── Prerequisites (draft, by embedding similarity over earlier sessions) ───────────

def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def _profile(s: Session) -> str:
    kt = "; ".join(s.key_takeaways) if s.key_takeaways else "; ".join(s.concept_tags[:8])
    return f"{s.title} — {kt}".strip(" —")


def _has_content(s: Session) -> bool:
    """A real teaching session (not an orientation / revision stub). Stubs make noisy prereqs."""
    return len(s.text) >= 1000


def _compute_prereqs(sessions: list[Session]) -> None:
    vecs = embed_texts([_profile(s) for s in sessions])
    for i, s in enumerate(sessions):
        if not _has_content(s):                  # orientation / revision stub → no assumed prior knowledge
            continue
        scored = []
        for j in range(i):                       # only sessions earlier in the global sequence
            if not _has_content(sessions[j]):     # never offer a stub as a prerequisite
                continue
            scored.append((_cosine(vecs[i], vecs[j]), sessions[j]))
        scored.sort(key=lambda t: t[0], reverse=True)

        kept = [(sim, p) for sim, p in scored if sim >= FLOOR][:MAX_PREREQS]
        if not kept and scored and scored[0][0] >= 0.30:   # nothing cleared floor → best single, flagged weak
            kept = [scored[0]]
        for sim, p in kept:
            why = "; ".join(p.key_takeaways[:2]) if p.key_takeaways else (
                  "; ".join(p.concept_tags[:2]) if p.concept_tags else "(shared theme)")
            s.prereqs.append({
                "title": p.title,
                "course": p.course_name,
                "cross": p.course_slug != s.course_slug,
                "weak": sim < STRONG,
                "sim": round(float(sim), 2),
                "why": f"Provides: {why}",
            })


# ── Cell rendering + XLSX ──────────────────────────────────────────────────────────

def _prereq_cell(s: Session) -> str:
    lines = []
    for p in s.prereqs:
        tag = f"  [{p['course']}]" if p["cross"] else ""
        flag = " ⚠" if p["weak"] else ""
        lines.append(f"{p['title']}{tag}{flag}  (sim {p['sim']})")
    return "\n".join(lines) if lines else "— (course entry point)"


def _why_cell(s: Session) -> str:
    return "\n".join(p["why"] for p in s.prereqs) if s.prereqs else "First in sequence — no prior knowledge assumed"


def _write_xlsx(sessions: list[Session], out_path: Path) -> None:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    wrap = Alignment(wrap_text=True, vertical="top")
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="305496")
    widths = [5, 34, 46, 46, 30, 40, 46]

    by_course: dict[str, list[Session]] = {}
    for s in sessions:
        by_course.setdefault(s.course_slug, []).append(s)

    for course_slug, course_name in COURSE_ORDER:
        rows = by_course.get(course_slug)
        if not rows:
            continue
        ws = wb.create_sheet(title=course_name[:31])
        ws.append(COLUMNS)
        for ci, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(ci)].width = w
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        for s in rows:
            ws.append([
                s.num_in_course,
                s.title,
                "\n".join(f"• {k}" for k in s.key_takeaways) if s.key_takeaways else "",
                s.outline,
                "\n".join(f"• {t}" for t in s.tools) if s.tools else "",
                _prereq_cell(s),
                _why_cell(s),
            ])
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = wrap
        ws.freeze_panes = "A2"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


# ── CLI ────────────────────────────────────────────────────────────────────────────

def main() -> None:
    ap = argparse.ArgumentParser(description="Build the course-prerequisites XLSX from the DB.")
    ap.add_argument("--out", default="gen-ai-course-data/course-prerequisites.xlsx")
    ap.add_argument("--limit", type=int, default=None, help="first N sessions per course (quick test)")
    ap.add_argument("--course", default=None, help="restrict to one course slug")
    ap.add_argument("--no-llm", action="store_true", help="skip LLM extraction (takeaways=outcomes, tools blank)")
    ap.add_argument("--dry-run", action="store_true", help="compute + print, do not write the xlsx")
    args = ap.parse_args()

    print("Loading sessions from catalog…")
    sessions = _load_sessions(args.limit, args.course)
    print(f"  {len(sessions)} sessions across {len({s.course_slug for s in sessions})} course(s)")

    print("Attaching reading material (source namespace)…")
    _attach_source(sessions)
    missing = [s.title for s in sessions if not s.text]
    if missing:
        print(f"  ⚠ {len(missing)} sessions have no source text: {missing[:5]}")

    print(f"Deriving outline / key-takeaways / tools ({'LLM' if not args.no_llm else 'no-LLM'})…")
    _derive(sessions, use_llm=not args.no_llm)

    print("Computing draft prerequisites (embedding similarity over earlier sessions)…")
    _compute_prereqs(sessions)

    if args.dry_run:
        for s in sessions:
            print(f"\n[{s.course_name} #{s.num_in_course}] {s.title}")
            print(f"  takeaways: {s.key_takeaways}")
            print(f"  tools    : {s.tools}")
            print(f"  prereqs  : {[p['title'] + ('⚠' if p['weak'] else '') for p in s.prereqs]}")
        print("\n(dry-run — no file written)")
        return

    out_path = Path(args.out)
    _write_xlsx(sessions, out_path)
    print(f"\n✅ Wrote {out_path}  ({len(sessions)} sessions)")


if __name__ == "__main__":
    main()
