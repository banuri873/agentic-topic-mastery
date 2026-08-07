"""Content Currency Audit workflow nodes (Feature 12).

A 5th, single-session workflow ("content_audit"). Accuracy-first phase: judge each item Correct /
Incorrect / Uncertain against authoritative docs, reuse the external source-of-truth across runs, and
converge to 100% via an in-run Agree/Disagree → re-judge loop.

    assemble → gather_artifacts → scan_claims → verify_sources → judge_items
             → audit_gate (👤) ⟲ refine_judgments → finalize_audit → END

Design contracts:
* **Portal content is always fresh; only the EXTERNAL docs are cached.** Every reading section / quiz
  question / slide / transcript is re-gathered, re-scanned, and re-judged every run. `verify_sources`
  establishes a reusable **currency fact per entity** (tool/model/API) — a fresh cached fact is reused
  (no web), a new/stale one is investigated and upserted (`memory.get/put_audit_entity`, verdict-
  dependent TTL). Portal-item judgments are never cached.
* **Every item gets a status** (`correct` | `incorrect` | `uncertain`) so the reviewer sees full
  coverage — nothing is silently skipped.
* **In-run learning to 100%.** A Disagree(+reason) corrects the cached fact (`human_verified`), distils a
  reusable lesson (`memory.put_audit_lesson`), and `refine_judgments` re-judges just those items with the
  correction + lessons injected — looping the gate until the reviewer agrees with everything. Lessons +
  human-verified facts carry to future runs.
* **No portal edits this phase.** The before→after snippet-patch machinery (`_apply_one`/`_rezip_quiz`)
  stays dormant for the later replacement phase.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Any, Dict, List

from langgraph.types import interrupt
from pydantic import BaseModel, Field

from backend.agent.audit_tools import investigate
from backend.agent.concurrency import pmap
from backend.agent.events import emit, flush_events
from backend.agent.export import write_portal_zip
from backend.agent.llm import fill, get_critic_llm, load_prompt
from backend.agent.nodes import _split_into_sections
from backend.agent.slides import extract_slide_text, slide_is_live
from backend.memory import (
    app_store, get_audit_entity, get_audit_lessons, get_source, iso_age_days, put_audit_entity,
    put_audit_lesson,
)
from backend.settings import settings

_log = logging.getLogger(__name__)

# Which on-disk quiz outputs to gather, and the set_label export.write_portal_zip expects.
_QUIZ_LAYOUTS = [
    ("classroom_quiz", "set_01", "set_a", "classroom_quiz.md"),
    ("classroom_quiz", "set_02", "set_b", "classroom_quiz.md"),
    ("mcq_practice", None, "pool", "mcq_practice.md"),
    ("module_quiz", None, "module", "module_quiz.md"),
]
_MEMBERS = [("Default_new", "default_new", "question"),
            ("Code Analysis MCQs", "code_analysis", "coding_question")]


# ── Structured scan schema (cheap first pass) ─────────────────────────────────────
class _ScanItem(BaseModel):
    item_id: str
    entities: List[str] = Field(default_factory=list)
    risk: str = "none"                  # none | low | medium | high
    reason: str = ""


class _ScanBatch(BaseModel):
    items: List[_ScanItem] = Field(default_factory=list)


# ── Rendering helpers ─────────────────────────────────────────────────────────────
def _render_quiz_item(entry: Dict[str, Any]) -> str:
    """A readable 'before' for one portal question JSON entry (standard or code shape)."""
    parts: List[str] = []
    q = entry.get("question")
    if isinstance(q, dict):
        parts.append(q.get("content", ""))
    if entry.get("question_text"):
        parts.append(entry["question_text"])
    for cm in entry.get("code_metadata") or []:
        if cm.get("code_data"):
            parts.append("CODE:\n" + cm["code_data"])
    for opt in entry.get("options") or []:
        mark = "*" if opt.get("is_correct") else " "
        parts.append(f"[{mark}] {opt.get('content','')}")
    for io in entry.get("input_output") or []:
        if io.get("output"):
            parts.append("OUTPUT: " + " | ".join(map(str, io["output"])))
    expl = entry.get("explanation_for_answer")
    if isinstance(expl, dict) and expl.get("content"):
        parts.append("EXPLANATION: " + expl["content"])
    return "\n".join(p for p in parts if p).strip()


def _read_catalog_sources(course: str, session: str) -> List[Dict[str, Any]]:
    """slides + transcript rows for a session from the relational catalog. Fail-safe: any error (no
    catalog, slug mismatch, DB down) returns [] so the audit still runs on reading+quizzes."""
    try:
        from backend.db import connect as db_connect
        sql = (
            "SELECT src.source_type, src.title, src.url, src.text, src.fetch_status "
            "FROM catalog_session_sources src "
            "JOIN catalog_sessions s ON src.session_id = s.session_id "
            "JOIN catalog_courses c ON s.course_id = c.course_id "
            "WHERE c.course_slug = %s AND s.session_slug = %s "
            "AND src.source_type IN ('slides', 'transcript') "
            "ORDER BY src.source_type, src.source_order"
        )
        with db_connect() as conn, conn.cursor() as cur:
            cur.execute(sql, (course, session))
            cols = [d[0] for d in cur.description]
            rows = [dict(zip(cols, r)) for r in cur.fetchall()]
        if not rows:   # course slug may differ from the reading-material dir slug — try session-only
            with db_connect() as conn, conn.cursor() as cur:
                cur.execute(sql.replace("c.course_slug = %s AND ", ""), (session,))
                cols = [d[0] for d in cur.description]
                rows = [dict(zip(cols, r)) for r in cur.fetchall()]
        return rows
    except Exception as exc:
        _log.warning("audit: catalog sources lookup failed (%s) — slides/transcript skipped", type(exc).__name__)
        return []


def _read_bank_questions(course: str, session: str) -> List[Dict[str, Any]]:
    """The session's OBJECTIVE + CODING questions from the catalog DB (`catalog_bank_questions`) — the
    real course questions (not the app's generated quizzes). Fail-safe: any error returns [] so the
    audit still runs on the rest."""
    try:
        from backend.db import connect as db_connect
        sql = (
            "SELECT q.bank_question_id, q.object_type, q.question_type, q.short_text, q.stem, "
            "q.options, q.answer, q.explanation, q.codes, q.test_cases, "
            "COALESCE(u.display_name, u.resolved_name, u.unit_name) AS unit_label "
            "FROM catalog_bank_questions q "
            "JOIN catalog_sessions s ON q.session_id = s.session_id "
            "JOIN catalog_courses c ON s.course_id = c.course_id "
            "LEFT JOIN catalog_units u ON q.unit_id = u.unit_id "
            "WHERE c.course_slug = %s AND s.session_slug = %s "
            "ORDER BY unit_label NULLS LAST, q.content_order NULLS LAST, q.bank_question_id"
        )
        with db_connect() as conn, conn.cursor() as cur:
            cur.execute(sql, (course, session))
            cols = [d[0] for d in cur.description]
            rows = [dict(zip(cols, r)) for r in cur.fetchall()]
        if not rows:   # course slug may differ from the reading-material dir slug — try session-only
            with db_connect() as conn, conn.cursor() as cur:
                cur.execute(sql.replace("c.course_slug = %s AND ", ""), (session,))
                cols = [d[0] for d in cur.description]
                rows = [dict(zip(cols, r)) for r in cur.fetchall()]
        return rows
    except Exception as exc:
        _log.warning("audit: bank-questions lookup failed (%s) — objective questions skipped", type(exc).__name__)
        return []


def _render_bank_question(row: Dict[str, Any]) -> str:
    """A readable 'before' for one catalog bank question, using the SAME markers as _render_quiz_item
    (CODE / [*]/[ ] options / OUTPUT / EXPLANATION) so the review UI renders it as a formatted question."""
    parts: List[str] = []
    stem = row.get("stem") or row.get("short_text") or ""
    if stem:
        parts.append(stem)
    codes = row.get("codes")
    if isinstance(codes, list):
        for c in codes:
            txt = (c.get("code_data") or c.get("content") or c.get("code") or "") if isinstance(c, dict) else str(c)
            if txt:
                parts.append("CODE:\n" + txt)
    elif isinstance(codes, str) and codes.strip():
        parts.append("CODE:\n" + codes)
    opts = row.get("options")
    if isinstance(opts, list):
        for o in opts:
            if isinstance(o, dict):
                parts.append(f"[{'*' if o.get('is_correct') else ' '}] {o.get('content', '')}")
    ans = row.get("answer")
    if isinstance(ans, str) and ans.strip():
        parts.append("OUTPUT: " + ans.strip())
    tcs = row.get("test_cases")
    if isinstance(tcs, list) and tcs:
        lines = [str(t.get("display_text", "")) for t in tcs if isinstance(t, dict) and t.get("display_text")]
        if lines:
            parts.append("TEST CASES:\n" + "\n".join(f"- {l}" for l in lines))
    expl = row.get("explanation")
    if expl:
        parts.append("EXPLANATION: " + expl)
    return "\n".join(p for p in parts if p).strip()


# ── Node 1: gather ────────────────────────────────────────────────────────────────
def gather_artifacts(state: Dict[str, Any]) -> Dict[str, Any]:
    """Collect every auditable item for the session, reading baselines from the FILES we will write."""
    run_id, course, session = state["run_id"], state["course"], state["session"]
    items: List[Dict[str, Any]] = []

    # 1) Reading material — prefer the on-disk .md (editable); fall back to DB source (findings-only).
    md_path = os.path.join(settings.quizzes_dir, os.pardir, "reading_materials", course, f"{session}.md")
    md_path = os.path.normpath(md_path)
    reading_text, reading_editable, reading_file = "", False, ""
    if os.path.isfile(md_path):
        reading_text = open(md_path, encoding="utf-8").read()
        reading_editable, reading_file = True, md_path
    else:
        src = get_source(app_store(), course, session)
        reading_text = (src or {}).get("text", "") if src else ""
    for i, sec in enumerate(_split_into_sections(reading_text)):
        items.append({
            "item_id": f"reading::{i}", "kind": "reading_section", "artifact": "reading_material",
            "title": sec.get("heading", f"section {i}"), "before": sec["text"],
            "editable": reading_editable, "apply": {"kind": "reading", "file": reading_file},
        })

    # 2) Quizzes — every generated question across the session's workflows (editable via JSON patch).
    for wf, subdir, set_label, md_name in _QUIZ_LAYOUTS:
        wf_dir = os.path.join(settings.quizzes_dir, course, session, wf)
        base_dir = os.path.join(wf_dir, subdir) if subdir else wf_dir
        if not os.path.isdir(base_dir):
            continue
        md_file = os.path.join(base_dir, md_name)
        for folder, member_key, kind in _MEMBERS:
            member_dir = os.path.join(base_dir, folder)
            if not os.path.isdir(member_dir):
                continue
            for fname in sorted(f for f in os.listdir(member_dir) if f.endswith(".json")):
                jpath = os.path.join(member_dir, fname)
                try:
                    entries = json.load(open(jpath, encoding="utf-8"))
                except Exception:
                    continue
                label = f"{wf}/{subdir}" if subdir else wf
                for idx, entry in enumerate(entries or []):
                    items.append({
                        "item_id": f"{wf}::{subdir or 'pool'}::{member_key}::{idx}",
                        "kind": kind, "artifact": label,
                        "title": entry.get("question_key", f"q{idx}"),
                        "before": _render_quiz_item(entry),
                        "editable": True,
                        "apply": {"kind": "quiz", "file": jpath, "member": member_key, "index": idx,
                                  "md_file": md_file, "workflow": wf, "set_label": set_label,
                                  "question_key": entry.get("question_key", "")},
                    })

    # 3) Slides (findings-only — no local file) + 4) Transcript (findings-only).
    cat = _read_catalog_sources(course, session)
    slide_i = trans_i = 0
    for row in cat:
        if row.get("source_type") == "slides":
            url = row.get("url") or ""
            text = ""
            if settings.audit_slide_extract_enabled and url:
                text = extract_slide_text(url)
            live = slide_is_live(url) if url else None
            before = text or (f"(slide text could not be extracted; title: {row.get('title','')}; "
                              f"url {'reachable' if live else 'UNREACHABLE' if live is False else 'unknown'})")
            items.append({
                "item_id": f"slide::{slide_i}", "kind": "slide", "artifact": "slides",
                "title": row.get("title") or f"slide {slide_i}", "before": before,
                "editable": False, "apply": {"kind": "none"}, "url": url,
            })
            slide_i += 1
        elif row.get("source_type") == "transcript":
            text = (row.get("text") or "").strip()
            status = row.get("fetch_status")
            status_note = f"; status: {status}" if status else ""
            before = text[:6000] if text else (
                "(transcript content unavailable — the source URL could not be fetched"
                f"{status_note}. The link may be expired.)")
            items.append({
                "item_id": f"transcript::{trans_i}", "kind": "transcript", "artifact": "transcript",
                "title": row.get("title") or "transcript", "before": before,
                "editable": False, "apply": {"kind": "none"}, "url": row.get("url") or "",
            })
            trans_i += 1

    # 5) Objective + coding questions from the catalog DB (the real course questions — findings-only;
    #    the source-of-truth catalog is not mutated by the audit).
    bank_i = 0
    for q in _read_bank_questions(course, session):
        kind = "coding_question" if (q.get("object_type") or "").upper() == "CODING_QUESTIONS" else "question"
        # Segregate by the catalog unit (Classroom Quiz A/B, MCQ Practice, Module Quiz) → its own toggle.
        unit = (q.get("unit_label") or "Objective questions").strip()
        items.append({
            "item_id": f"bank::{q['bank_question_id']}", "kind": kind, "artifact": f"question_bank::{unit}",
            "title": q.get("short_text") or (q.get("stem") or "")[:60] or q.get("question_type") or "question",
            "before": _render_bank_question(q), "editable": False, "apply": {"kind": "none"},
        })
        bank_i += 1

    emit(run_id, "audit_gather", {
        "total": len(items),
        "reading": sum(1 for it in items if it["kind"] == "reading_section"),
        "questions": sum(1 for it in items if it["kind"] in ("question", "coding_question")),
        "question_bank": bank_i,
        "slides": slide_i, "transcript": trans_i, "reading_editable": reading_editable,
    })
    return {"audit_artifacts": items, "status": "running"}


# ── Node 2: scan (cheap triage) ───────────────────────────────────────────────────
def _scan_batch(batch: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    listing = "\n\n".join(f"[{it['item_id']}] ({it['kind']}) {it['before'][:600]}" for it in batch)
    prompt = fill(load_prompt("24_audit_scan"), items=listing)
    try:
        res = get_critic_llm().with_structured_output(_ScanBatch).invoke(prompt)
        by_id = {s.item_id: s for s in res.items}
    except Exception as exc:
        _log.warning("audit scan batch failed (%s) — marking batch low-risk", type(exc).__name__)
        by_id = {}
    out = []
    for it in batch:
        s = by_id.get(it["item_id"])
        out.append({"item_id": it["item_id"],
                    "entities": (s.entities if s else []),
                    "risk": (s.risk if s else "none"),
                    "reason": (s.reason if s else "")})
    return out


def scan_claims(state: Dict[str, Any]) -> Dict[str, Any]:
    """Cheap, web-free triage: extract checkable entities + staleness risk per item, batched."""
    run_id = state["run_id"]
    items: List[Dict[str, Any]] = state.get("audit_artifacts", [])
    if not items:
        return {"audit_claims": [], "status": "running"}
    batches = [items[i:i + 12] for i in range(0, len(items), 12)]
    results = pmap(_scan_batch, batches)
    claims: List[Dict[str, Any]] = []
    for r in results:
        claims.extend(r or [])
    risky = sum(1 for c in claims if c["risk"] in ("medium", "high"))
    emit(run_id, "audit_scan", {"scanned": len(claims), "flagged": risky})
    return {"audit_claims": claims, "status": "running"}


# ── Node 3: verify — establish CURRENCY FACTS for the flagged items' entities (cache-backed) ──
_RISK_RANK = {"high": 3, "medium": 2, "low": 1, "none": 0}


def _ttl_for(verdict: str, human_verified: bool) -> int:
    if human_verified:
        return settings.audit_ttl_human_verified_days
    return {"current": settings.audit_ttl_current_days,
            "deprecated": settings.audit_ttl_deprecated_days}.get(verdict, settings.audit_ttl_uncertain_days)


def _entity_fresh(fact: Dict[str, Any]) -> bool:
    return iso_age_days(fact.get("last_checked", "")) < _ttl_for(
        fact.get("verdict", "uncertain"), bool(fact.get("human_verified")))


def verify_sources(state: Dict[str, Any]) -> Dict[str, Any]:
    """Establish a currency FACT per unique entity across the flagged items. Reuse a fresh cached fact
    (no web); otherwise run the tool-using investigator and upsert the fact. Portal content is NOT judged
    here — only the reusable EXTERNAL facts are built. Web scales with distinct new/stale entities."""
    run_id = state["run_id"]
    force = bool(state.get("force_refresh"))
    items = {it["item_id"]: it for it in state.get("audit_artifacts", [])}
    claims = {c["item_id"]: c for c in state.get("audit_claims", [])}
    store = app_store()

    flagged = [iid for iid, c in claims.items() if _RISK_RANK.get(c.get("risk"), 0) >= 2]
    ent_ctx: Dict[str, str] = {}
    for iid in flagged:
        ctx = (items.get(iid, {}).get("before", "") or "")[:400]
        for e in (claims.get(iid, {}).get("entities") or []):
            e = (e or "").strip()
            if e and e not in ent_ctx:
                ent_ctx[e] = ctx
    entities = list(ent_ctx.keys())[: settings.audit_max_verify_items]
    # Announce the phase up-front (with the count) so the UI flips to "Verifying N entities…" immediately,
    # instead of looking frozen for the whole web-backed pass. A second emit below reports the result.
    emit(run_id, "audit_verify", {"phase": "start", "entities": len(entities)})
    flush_events()
    reused = {"n": 0}

    def _fact_for(entity: str) -> Dict[str, Any]:
        if not force:
            cached = get_audit_entity(store, entity)
            if cached and _entity_fresh(cached):
                reused["n"] += 1
                return cached
        fact = investigate(entity, context=ent_ctx.get(entity, ""), force_refresh=force)
        put_audit_entity(store, entity, entity_type=fact.get("entity_type", ""),
                         verdict=fact.get("verdict", "uncertain"), reason=fact.get("reason", ""),
                         source_urls=fact.get("source_urls", []), evidence=fact.get("evidence", ""),
                         confidence=fact.get("confidence", 0.0), run_id=run_id)
        merged = get_audit_entity(store, entity) or fact
        merged["consulted"] = fact.get("consulted", [])   # keep this run's retrieval trace for the UI
        return merged

    facts = pmap(_fact_for, entities) if entities else []
    entity_facts = {f["entity"]: f for f in facts}
    emit(run_id, "audit_verify", {"entities": len(entities), "reused_from_cache": reused["n"],
                                  "investigated": len(entities) - reused["n"]})
    return {"audit_entities": entity_facts, "status": "running"}


# ── Node 4: judge — Correct / Incorrect / Uncertain PER ITEM (fresh every run) ────────────────────
class _ItemJudge(BaseModel):
    item_id: str
    status: str = "correct"            # correct | incorrect | uncertain
    reason: str = ""
    entities: List[str] = Field(default_factory=list)


class _JudgeBatch(BaseModel):
    items: List[_ItemJudge] = Field(default_factory=list)


class _LessonList(BaseModel):
    lessons: List[str] = Field(default_factory=list)


def _render_facts(entity_facts: Dict[str, Any]) -> str:
    if not entity_facts:
        return "(none)"
    lines = []
    for e, f in entity_facts.items():
        src = (f.get("source_urls") or [""])[0]
        lines.append(f"- {e}: {f.get('verdict','uncertain').upper()} — {f.get('reason','')}"
                     + (f"  [{src}]" if src else ""))
    return "\n".join(lines)


def _render_lessons(lessons: List[Dict[str, Any]]) -> str:
    return "\n".join(f"- {l.get('lesson','')}" for l in lessons) or "(none yet)"


def _judge(run_id: str, to_judge: List[Dict[str, Any]], entity_facts: Dict[str, Any],
           lessons: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Cheap, no-web LLM judge over items using established entity facts + learned lessons."""
    if not to_judge:
        return {}
    facts_block = _render_facts(entity_facts)
    lessons_block = _render_lessons(lessons)
    batches = [to_judge[i:i + 10] for i in range(0, len(to_judge), 10)]

    def _one_batch(batch):
        listing = "\n\n".join(f"[{it['item_id']}] ({it['kind']}) {it['before'][:700]}" for it in batch)
        prompt = fill(load_prompt("27_audit_judge"), entity_facts=facts_block,
                      lessons=lessons_block, items=listing)
        try:
            res = get_critic_llm().with_structured_output(_JudgeBatch).invoke(prompt)
            return {j.item_id: {"status": (j.status or "correct").lower(), "reason": j.reason,
                                "entities": list(j.entities or [])} for j in res.items}
        except Exception as exc:
            _log.warning("audit judge batch failed (%s)", type(exc).__name__)
            return {}
    out: Dict[str, Dict[str, Any]] = {}
    for res in pmap(_one_batch, batches):
        out.update(res or {})
    return out


def _sources_for(entities: List[str], entity_facts: Dict[str, Any]) -> List[str]:
    urls: List[str] = []
    for e in entities or []:
        for u in (entity_facts.get(e, {}).get("source_urls") or []):
            if u not in urls:
                urls.append(u)
    return urls


def _consulted_for(entities: List[str], entity_facts: Dict[str, Any]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for e in entities or []:
        out.extend(entity_facts.get(e, {}).get("consulted") or [])
    return out


def _build_findings(items, claims, entity_facts, judged) -> List[Dict[str, Any]]:
    findings = []
    for it in items:
        iid = it["item_id"]
        j = judged.get(iid)
        status = (j or {}).get("status") if j else "correct"
        if status not in ("correct", "incorrect", "uncertain"):
            status = "uncertain"
        ents = (j or {}).get("entities") or (claims.get(iid, {}).get("entities") or [])
        findings.append({
            "qid": iid, "item_id": iid, "kind": it["kind"], "artifact": it["artifact"],
            "title": it["title"], "before": it["before"], "status": status,
            "reason": (j or {}).get("reason", "") or claims.get(iid, {}).get("reason", ""),
            "entities": [{"entity": e, "verdict": entity_facts.get(e, {}).get("verdict", ""),
                          "reason": entity_facts.get(e, {}).get("reason", ""),
                          "sources": entity_facts.get(e, {}).get("source_urls", [])} for e in ents],
            "source_urls": _sources_for(ents, entity_facts),
            "consulted": _consulted_for(ents, entity_facts),
            "apply": it.get("apply", {"kind": "none"}),   # how a correction would be written back (Feature 12b)
        })
    return findings


def _summarize(findings, grades=None) -> Dict[str, Any]:
    grades = grades or {}
    graded = [f for f in findings if f["qid"] in grades]
    agreed = sum(1 for f in graded if grades[f["qid"]].get("agree"))
    return {
        "total": len(findings),
        "correct": sum(1 for f in findings if f["status"] == "correct"),
        "incorrect": sum(1 for f in findings if f["status"] == "incorrect"),
        "uncertain": sum(1 for f in findings if f["status"] == "uncertain"),
        "graded": len(graded), "agreed": agreed,
        "accuracy": round(agreed / len(graded), 3) if graded else None,
    }


def judge_items(state: Dict[str, Any]) -> Dict[str, Any]:
    """Judge EVERY item Correct/Incorrect/Uncertain (fresh each run). Flagged items go through the LLM
    judge with the entity facts + learned lessons; non-flagged items are Correct (nothing checkable)."""
    run_id = state["run_id"]
    items = state.get("audit_artifacts", [])
    claims = {c["item_id"]: c for c in state.get("audit_claims", [])}
    entity_facts = state.get("audit_entities", {})
    lessons = get_audit_lessons(app_store(), limit=8)

    flagged = [it for it in items if _RISK_RANK.get(claims.get(it["item_id"], {}).get("risk"), 0) >= 2]
    judged = _judge(run_id, flagged, entity_facts, lessons)
    findings = _build_findings(items, claims, entity_facts, judged)
    summary = _summarize(findings)
    emit(run_id, "audit_judge", summary)
    return {"audit_findings": findings, "audit_summary": summary, "audit_refine_round": 0,
            "status": "running"}


# ── Node 4b: draft_fixes — propose a corrected version for each flagged, editable item ───────────
class _Rewrite(BaseModel):
    before_snippet: str = Field("", description="the exact stale text to replace, copied VERBATIM from the content")
    after_snippet: str = Field("", description="the corrected replacement text (current, accurate)")
    note: str = Field("", description="one short plain-language line on what changed and why")


def _draft_one(finding: Dict[str, Any], item: Dict[str, Any], entity_facts: Dict[str, Any]) -> Dict[str, Any]:
    """Ask the model for a correction. Reading → whole-section rewrite (before_snippet is the exact
    section text, so the on-disk replace is guaranteed to match). Quiz → a minimal verbatim phrase."""
    kind = finding.get("kind", "")
    ents = [e.get("entity", "") for e in (finding.get("entities") or []) if e.get("entity")]
    facts = _render_facts({e: entity_facts.get(e, {}) for e in ents}) if ents else "(none)"
    whole = kind == "reading_section"
    prompt = fill(load_prompt("29_audit_rewrite"),
                  kind=kind, mode=("whole_section" if whole else "phrase"),
                  reason=finding.get("reason", ""), facts=facts, content=item.get("before", ""))
    try:
        rw: _Rewrite = get_critic_llm().with_structured_output(_Rewrite).invoke(prompt)
    except Exception as exc:
        _log.warning("audit rewrite failed for %s (%s)", finding.get("qid"), type(exc).__name__)
        return {}
    after = (rw.after_snippet or "").strip()
    if not after:
        return {}
    if whole:
        before = item.get("before", "")   # exact section text → exact on-disk match
        if not before or after == before.strip():
            return {}
        return {"before_snippet": before, "after_snippet": after, "after": after, "fix_note": rw.note}
    before = (rw.before_snippet or "").strip()
    if not before or before == after:
        return {}
    return {"before_snippet": before, "after_snippet": after, "after": after, "fix_note": rw.note}


def draft_fixes(state: Dict[str, Any]) -> Dict[str, Any]:
    """For each FLAGGED, editable finding (reading/quiz), draft a corrected version the reviewer can
    approve/edit at the gate. Correct items and non-editable ones (slides/transcript) get no draft."""
    run_id = state["run_id"]
    items = {it["item_id"]: it for it in state.get("audit_artifacts", [])}
    findings: List[Dict[str, Any]] = state.get("audit_findings", [])
    entity_facts = state.get("audit_entities", {})
    # Draft for editable items (reading/quiz → applied on finish) AND for DB question-bank items
    # (kind question/coding with apply.kind "none" → suggestion shown, but NOT written back).
    targets = [f for f in findings
               if f.get("status") in ("incorrect", "uncertain")
               and not f.get("after_snippet")
               and ((f.get("apply") or {}).get("kind") in ("reading", "quiz")
                    or f.get("kind") in ("question", "coding_question"))]

    def _do(f):
        return f["qid"], _draft_one(f, items.get(f["qid"], {}), entity_facts)

    drafted = {qid: d for qid, d in (pmap(_do, targets) if targets else []) if d}
    for f in findings:
        if f["qid"] in drafted:
            f.update(drafted[f["qid"]])
    flagged = sum(1 for f in findings if f.get("status") != "correct")
    emit(run_id, "audit_draft", {"total": len(findings), "suggested": len(drafted),
                                 "needs_review": max(0, flagged - len(drafted))})
    return {"audit_findings": findings, "status": "running"}


# ── Node 5: human gate (⟲ refine) ─────────────────────────────────────────────────
def audit_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """👤 Every item with a status chip (Correct/Incorrect/Uncertain) + reason + evidence + retrieval.
    Reviewer grades each Agree/Disagree, then chooses 're-judge with feedback' (loop) or 'finish'."""
    run_id = state["run_id"]
    payload = {"gate": "audit", "summary": state.get("audit_summary", {}),
               "findings": state.get("audit_findings", []),
               "source_allowlist": settings.audit_source_allowlist,
               "round": int(state.get("audit_refine_round", 0)),
               "max_rounds": settings.audit_max_refine_rounds}
    emit(run_id, "awaiting_human", payload)
    flush_events()
    decision = interrupt(payload) or {}
    grades = decision.get("grades", {}) if isinstance(decision, dict) else {}
    action = decision.get("action", "finish") if isinstance(decision, dict) else "finish"
    return {"audit_grades": grades, "audit_action": action, "status": "running"}


def route_after_audit_gate(state: Dict[str, Any]) -> str:
    """Loop to refine while the reviewer asked to re-judge, there are disagreements, and rounds remain."""
    grades = state.get("audit_grades", {}) or {}
    disagreed = [iid for iid, g in grades.items() if not g.get("agree")]
    if (state.get("audit_action") == "refine" and disagreed
            and int(state.get("audit_refine_round", 0)) < settings.audit_max_refine_rounds):
        return "refine_judgments"
    return "finalize_audit"


def refine_judgments(state: Dict[str, Any]) -> Dict[str, Any]:
    """IN-RUN correction: apply reviewer corrections (human-verify entity facts + distil lessons), then
    RE-JUDGE the disagreed items with the correction + lessons injected. Loops back to the gate."""
    run_id = state["run_id"]
    store = app_store()
    items = {it["item_id"]: it for it in state.get("audit_artifacts", [])}
    claims = {c["item_id"]: c for c in state.get("audit_claims", [])}
    findings = {f["qid"]: f for f in state.get("audit_findings", [])}
    entity_facts = dict(state.get("audit_entities", {}))
    grades = state.get("audit_grades", {}) or {}
    disagreed = {iid: g for iid, g in grades.items() if not g.get("agree")}

    # 1) reviewer corrections → pin the relevant entity facts as human_verified
    disagreement_lines = []
    for iid, g in disagreed.items():
        f = findings.get(iid, {})
        corrected = g.get("corrected_status", "")
        reason = g.get("reason", "")
        disagreement_lines.append(f"- item {iid}: agent said '{f.get('status','')}', reviewer says "
                                  f"'{corrected or 'wrong'}' — {reason}")
        for ent in f.get("entities", []):
            e = ent.get("entity", "")
            if e and corrected in ("correct", "incorrect"):
                v = "current" if corrected == "correct" else "deprecated"
                put_audit_entity(store, e, verdict=v, reason=f"reviewer correction: {reason}",
                                 human_verified=True, run_id=run_id)
                entity_facts[e] = get_audit_entity(store, e) or entity_facts.get(e, {})

    # 2) distil generic lessons from the disagreement reasons and persist them
    lessons_written = []
    if disagreement_lines:
        try:
            res = get_critic_llm().with_structured_output(_LessonList).invoke(
                fill(load_prompt("28_audit_lesson_distill"), disagreements="\n".join(disagreement_lines)))
            for lsn in (res.lessons or []):
                if lsn.strip():
                    put_audit_lesson(store, lsn.strip(), run_id=run_id)
                    lessons_written.append(lsn.strip())
        except Exception as exc:
            _log.warning("audit lesson distil failed (%s)", type(exc).__name__)

    # 3) re-judge the disagreed items with corrections + all lessons injected
    lessons = get_audit_lessons(store, limit=12)
    to_rejudge = [items[iid] for iid in disagreed if iid in items]
    rejudged = _judge(run_id, to_rejudge, entity_facts, lessons)
    for iid, j in rejudged.items():
        if iid in findings:
            findings[iid] = _build_findings([items[iid]], claims, entity_facts, {iid: j})[0]

    new_round = int(state.get("audit_refine_round", 0)) + 1
    all_findings = list(findings.values())
    emit(run_id, "audit_refine", {"round": new_round, "rejudged": len(to_rejudge),
                                  "lessons": len(lessons_written)})
    return {"audit_findings": all_findings, "audit_entities": entity_facts,
            "audit_summary": _summarize(all_findings), "audit_refine_round": new_round,
            "status": "running"}


# ── Apply helpers ─────────────────────────────────────────────────────────────────
def _replace_in_obj(obj: Any, before: str, after: str) -> tuple[Any, int]:
    """Recursively replace `before`→`after` in all string values of a JSON-like object. Returns
    (new_obj, replacement_count)."""
    if isinstance(obj, str):
        if before and before in obj:
            return obj.replace(before, after), obj.count(before)
        return obj, 0
    if isinstance(obj, list):
        n = 0
        out = []
        for v in obj:
            nv, c = _replace_in_obj(v, before, after)
            out.append(nv); n += c
        return out, n
    if isinstance(obj, dict):
        n = 0
        out = {}
        for k, v in obj.items():
            nv, c = _replace_in_obj(v, before, after)
            out[k] = nv; n += c
        return out, n
    return obj, 0


def _patch_md_block(md_text: str, question_key: str, before: str, after: str) -> str:
    """Replace before→after only inside the -END- block whose QUESTION_KEY matches (so a shared token
    in another question's block is left alone)."""
    if not (before and question_key):
        return md_text
    blocks = md_text.split("-END-")
    for i, blk in enumerate(blocks):
        if f"QUESTION_KEY: {question_key}" in blk and before in blk:
            blocks[i] = blk.replace(before, after)
    return "-END-".join(blocks)


def _apply_one(finding: Dict[str, Any], edited_after: str | None) -> Dict[str, Any]:
    """Apply one accepted finding to disk. Returns {applied, note, rezip:(course? -> handled by caller)}."""
    ap = finding.get("apply", {})
    before = finding.get("before_snippet", "")
    after = edited_after if edited_after is not None else finding.get("after_snippet", "")
    if not before or not after or ap.get("kind") == "none":
        return {"applied": False, "note": "no applicable snippet / not editable"}

    if ap["kind"] == "reading":
        path = ap.get("file")
        if not path or not os.path.isfile(path):
            return {"applied": False, "note": "reading file missing"}
        text = open(path, encoding="utf-8").read()
        if before not in text:
            return {"applied": False, "note": "before-snippet not found in reading file"}
        open(path, "w", encoding="utf-8").write(text.replace(before, after, 1))
        return {"applied": True, "note": f"patched {os.path.basename(path)}"}

    if ap["kind"] == "quiz":
        jpath = ap.get("file")
        if not jpath or not os.path.isfile(jpath):
            return {"applied": False, "note": "quiz json missing"}
        entries = json.load(open(jpath, encoding="utf-8"))
        idx = ap.get("index", -1)
        if not (0 <= idx < len(entries)):
            return {"applied": False, "note": "entry index out of range"}
        entries[idx], n = _replace_in_obj(entries[idx], before, after)
        if n == 0:
            return {"applied": False, "note": "before-snippet not found in question"}
        json.dump(entries, open(jpath, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
        # keep the portal .md consistent (only this question's block)
        mdf = ap.get("md_file")
        if mdf and os.path.isfile(mdf):
            md = open(mdf, encoding="utf-8").read()
            open(mdf, "w", encoding="utf-8").write(_patch_md_block(md, ap.get("question_key", ""), before, after))
        return {"applied": True, "note": f"patched {os.path.basename(jpath)}", "rezip": ap}
    return {"applied": False, "note": "unknown apply kind"}


def _rezip_quiz(course: str, session: str, ap: Dict[str, Any]) -> None:
    """Rebuild the workflow's portal zip from the (patched) on-disk JSON members, preserving ids."""
    wf, set_label = ap["workflow"], ap["set_label"]
    subdir = {"set_a": "set_01", "set_b": "set_02"}.get(set_label)
    wf_dir = os.path.join(settings.quizzes_dir, course, session, wf)
    base_dir = os.path.join(wf_dir, subdir) if subdir else wf_dir
    parts: Dict[str, List[Any]] = {"default_new": [], "code_analysis": []}
    for folder, key in (("Default_new", "default_new"), ("Code Analysis MCQs", "code_analysis")):
        d = os.path.join(base_dir, folder)
        if os.path.isdir(d):
            for f in sorted(x for x in os.listdir(d) if x.endswith(".json")):
                parts[key] = json.load(open(os.path.join(d, f), encoding="utf-8"))
                break
    write_portal_zip(course, session, set_label, parts, wf)


def _apply_approved(course: str, session: str, findings: List[Dict[str, Any]],
                    grades: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Write back every correction the reviewer approved: agree=true + apply!=false + a drafted fix.
    Reading edits patch the .md; quiz edits patch the JSON (+ portal md) and trigger one re-zip per set.
    `_apply_one` no-ops safely if a snippet can't be found — never corrupts a file."""
    applied: List[Dict[str, Any]] = []
    rezips: Dict[str, Dict[str, Any]] = {}
    for f in findings:
        g = grades.get(f["qid"]) or {}
        if not (g.get("agree") is True and g.get("apply", True) is not False):
            continue
        if f.get("status") == "correct" or not f.get("after_snippet"):
            continue
        res = _apply_one(f, g.get("edited_after"))
        applied.append({"qid": f["qid"], "title": f.get("title", ""), "artifact": f.get("artifact", ""),
                        "applied": bool(res.get("applied")), "note": res.get("note", "")})
        if res.get("applied") and res.get("rezip"):
            ap = res["rezip"]
            rezips[f"{ap.get('workflow')}::{ap.get('set_label')}"] = ap
    for ap in rezips.values():
        try:
            _rezip_quiz(course, session, ap)
        except Exception as exc:
            _log.warning("audit re-zip failed (%s)", type(exc).__name__)
    return applied


# ── Node 6: finalize — persist grades, APPLY approved corrections, write the report ──
def finalize_audit(state: Dict[str, Any]) -> Dict[str, Any]:
    """Record the reviewer's grades, APPLY every approved correction to the underlying content
    (reading .md / quiz JSON + re-zip), write the report (md + json) + a downloadable zip, and compute
    the final accuracy."""
    run_id, course, session = state["run_id"], state["course"], state["session"]
    findings: List[Dict[str, Any]] = state.get("audit_findings", [])
    grades: Dict[str, Any] = state.get("audit_grades", {}) or {}
    applied = _apply_approved(course, session, findings, grades)
    summary = _summarize(findings, grades)
    summary["applied"] = sum(1 for a in applied if a["applied"])
    summary["apply_attempted"] = len(applied)

    out_dir = os.path.join(settings.quizzes_dir, course, session, "content_audit")
    os.makedirs(out_dir, exist_ok=True)
    md_path = os.path.join(out_dir, "audit_report.md")
    json_path = os.path.join(out_dir, "audit_report.json")
    open(md_path, "w", encoding="utf-8").write(_build_report(course, session, findings, summary, grades, applied))
    json.dump({"summary": summary, "findings": findings, "grades": grades, "applied": applied},
              open(json_path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    import zipfile
    zip_path = os.path.join(out_dir, f"{session}_content_audit.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(md_path, "audit_report.md")
        zf.write(json_path, "audit_report.json")

    emit(run_id, "audit_export", {"accuracy": summary.get("accuracy"), "report": md_path,
                                  "rounds": int(state.get("audit_refine_round", 0)),
                                  "applied": summary.get("applied", 0)})
    return {
        "audit_report_path": md_path,
        "audit_summary": summary,
        "audit_grades": grades,
        "audit_applied": applied,
        "exported": [{"set": "content_audit", "zip": zip_path, "report": md_path, "count": len(findings)}],
        "status": "done",
    }


def _build_report(course: str, session: str, findings: List[Dict[str, Any]],
                  summary: Dict[str, Any], grades: Dict[str, Any],
                  applied: List[Dict[str, Any]] | None = None) -> str:
    acc = summary.get("accuracy")
    acc_txt = f" · reviewer accuracy {int(acc*100)}% ({summary.get('agreed',0)}/{summary.get('graded',0)})" if acc is not None else ""
    lines = [f"# Content Currency Audit — {course} / {session}", "",
             (f"_{summary.get('total',0)} items · {summary.get('correct',0)} correct · "
              f"{summary.get('incorrect',0)} incorrect · {summary.get('uncertain',0)} uncertain{acc_txt}._"), ""]
    if applied:
        ok = [a for a in applied if a.get("applied")]
        lines.append(f"## Applied changes — {len(ok)}/{len(applied)} written back")
        for a in applied:
            mark = "✍️ applied" if a.get("applied") else "— skipped"
            lines.append(f"- **{a.get('title','')}** ({a.get('artifact','')}) — {mark}"
                         + (f": {a.get('note','')}" if a.get("note") else ""))
        lines.append("")
    by_artifact: Dict[str, List[Dict[str, Any]]] = {}
    for f in findings:
        by_artifact.setdefault(f["artifact"], []).append(f)
    for artifact, fs in by_artifact.items():
        lines.append(f"## {artifact}")
        for f in fs:
            chip = {"correct": "✅ correct", "incorrect": "❌ incorrect",
                    "uncertain": "⚠️ uncertain"}.get(f["status"], f["status"])
            g = grades.get(f["qid"]) or {}
            grade_mark = ""
            if g:
                grade_mark = " · 👍 agreed" if g.get("agree") else f" · 👎 disagreed ({g.get('corrected_status','')})"
            lines.append(f"- **{f['title']}** — {chip}{grade_mark}")
            if f["status"] != "correct":
                if f.get("reason"):
                    lines.append(f"  - why: {f['reason']}")
                for ent in (f.get("entities") or []):
                    if ent.get("verdict"):
                        lines.append(f"  - entity `{ent.get('entity','')}`: {ent.get('verdict','')} — {ent.get('reason','')}")
                for u in (f.get("source_urls") or []):
                    lines.append(f"  - cited source: {u}")
                for c in (f.get("consulted") or []):
                    if c.get("type") == "search":
                        lines.append(f"  - retrieved (search \"{c.get('query','')}\"): " + ", ".join(c.get("urls") or []))
                    elif c.get("type") == "fetch":
                        lines.append(f"  - retrieved (read): {c.get('url','')}")
        lines.append("")
    return "\n".join(lines) + "\n"
