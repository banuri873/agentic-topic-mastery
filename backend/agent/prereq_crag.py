"""Corrective RAG for prior-session context (Phase 2, Step 3).

Given the session a quiz is being generated for, build a compact "concepts students already learned"
block from its **prerequisite** sessions — course-grounded, self-correcting:

  1. look up the session's verified prerequisites (`memory.get_prerequisites`),
  2. retrieve chunks from each prerequisite's reading material (vector search, current outcomes = query),
  3. a cheap cosine floor drops obvious noise, then one LLM grader keeps only relevant passages,
  4. if a prerequisite has NO relevant passage, fall back to its curated Key Takeaways (never the web),
  5. assemble one labelled block, capped by a token budget.

The injected content is reading-material **passages** (the normal case); a prerequisite's Key Takeaways
appear only as the corrective fallback. Returns an empty block when disabled / no prerequisites / nothing
survives — so generation degrades to today's behaviour.
"""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor, TimeoutError as _FuturesTimeout
from dataclasses import dataclass, field
from typing import Any

from pydantic import BaseModel, Field

from backend.agent.concurrency import pmap
from backend.agent.llm import get_critic_llm, get_llm
from backend.memory import get_prerequisites
from backend.settings import settings

_log = logging.getLogger(__name__)

_HEADER = ("## CONCEPTS STUDENTS ALREADY LEARNED (from prerequisite sessions — use for grounding; "
           "do NOT write questions that test these directly)")

_GRADER_SYS = (
    "You grade whether a passage from a PRIOR lesson is genuinely useful background for a quiz on the "
    "CURRENT session's learning outcomes. relevant=true means it explains a concept or skill the current "
    "outcomes build upon. relevant=false means it is only same-topic, motivational, or unrelated. Judge "
    "each passage independently and use ONLY the text shown."
)


@dataclass
class PrereqContext:
    block: str                                  # the text to inject (or "" if none)
    details: list[dict] = field(default_factory=list)   # per-prerequisite decisions (for logging/tests)


class _PassageGrade(BaseModel):
    id: int
    relevant: bool = False


class _Grades(BaseModel):
    grades: list[_PassageGrade] = Field(default_factory=list)


def _est_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _grader_llm():
    # Relevance grading is a binary yes/no — the cheaper gen model handles it; the critic is overkill (A1).
    return get_llm() if settings.prereq_grader_on_gen_model else get_critic_llm()


def _grade(query: str, passages: list[tuple[int, str, str]]) -> set[int]:
    """Return the ids of passages the grader marks relevant. On timeout/failure, keep all (floor already
    applied) and log it — a stalled grader must never silently block generation (A5)."""
    if not passages:
        return set()
    listing = "\n\n".join(f"[{pid}] (from \"{title}\")\n{text[:700]}" for pid, title, text in passages)
    prompt = (f"CURRENT session outcomes:\n{query}\n\n"
              f"PASSAGES from prior sessions:\n{listing}\n\n"
              "For every passage id, return relevant true/false.")

    def _call():
        return _grader_llm().with_structured_output(_Grades).invoke(
            [{"role": "system", "content": _GRADER_SYS}, {"role": "user", "content": prompt}])

    try:
        with ThreadPoolExecutor(max_workers=1) as ex:
            res = ex.submit(_call).result(timeout=settings.prereq_grader_timeout)
        graded = {g.id: g.relevant for g in res.grades}
        # ids the grader forgot → treated as not relevant (the takeaways fallback still covers the prereq)
        return {pid for pid, _, _ in passages if graded.get(pid, False)}
    except _FuturesTimeout:
        _log.warning("prereq grader timed out after %ss; keeping %d passages",
                     settings.prereq_grader_timeout, len(passages))
        return {pid for pid, _, _ in passages}
    except Exception as exc:
        _log.warning("prereq grader failed (%s); keeping %d passages", type(exc).__name__, len(passages))
        return {pid for pid, _, _ in passages}


def get_prereq_context(store: Any, course: str, session: str, outcomes: list[str]) -> PrereqContext:
    """Prior-session context for a single-session run (mcq_practice, classroom_quiz)."""
    if not settings.prereq_enabled:
        return PrereqContext("", [])
    prereqs = get_prerequisites(store, course, session)[: settings.prereq_max_sessions]
    query = "; ".join(o for o in (outcomes or []) if o).strip() or session
    return _assemble_context(store, prereqs, query)


def get_prereq_context_multi(store: Any, course: str, sessions: list[str],
                             outcomes: list[str]) -> PrereqContext:
    """Prior-session context for a multi-session run (module_quiz): the UNION of the member sessions'
    prerequisites, EXCLUDING any prerequisite that is itself one of the module's own sessions (those
    are being tested, not prior knowledge)."""
    if not settings.prereq_enabled:
        return PrereqContext("", [])
    member = {(course, s) for s in (sessions or [])}
    seen: set = set()
    prereqs: list[dict] = []
    for s in (sessions or []):
        for p in get_prerequisites(store, course, s):
            key = (p.get("course_slug", ""), p.get("session_slug", ""))
            if key in member or key in seen:
                continue
            seen.add(key)
            prereqs.append(p)
    prereqs = prereqs[: settings.prereq_max_sessions]
    query = "; ".join(o for o in (outcomes or []) if o).strip() or (sessions[0] if sessions else "")
    return _assemble_context(store, prereqs, query)


def _assemble_context(store: Any, prereqs: list[dict], query: str) -> PrereqContext:
    """Shared core: retrieve → cosine-floor → LLM-grade → keep passages / takeaways fallback → assemble."""
    if not prereqs:
        return PrereqContext("", [])

    # 1–2. retrieve candidate passages per prerequisite (searches run in parallel — A3), cosine-floor filter
    def _search(pi_p):
        pi, p = pi_p
        ns = ("content", p.get("course_slug", ""), p.get("session_slug", ""))
        try:
            return pi, [h for h in store.search(ns, query=query, limit=settings.prereq_top_k)
                        if tuple(h.namespace) == ns]
        except Exception:
            return pi, []

    hits_by_pi = dict(pmap(_search, list(enumerate(prereqs))))
    candidates: list[dict] = []
    gid = 0
    for pi, p in enumerate(prereqs):
        for h in hits_by_pi.get(pi, []):
            score = float(getattr(h, "score", 0.0) or 0.0)
            text = (h.value or {}).get("text", "")
            if score < settings.prereq_similarity_floor or not text.strip():
                continue
            candidates.append({"gid": gid, "pi": pi, "title": p.get("title", ""),
                               "text": text, "score": round(score, 3)})
            gid += 1

    # 3. grade all candidates in one call
    relevant = _grade(query, [(c["gid"], c["title"], c["text"]) for c in candidates])

    # 4–5. per prerequisite: keep relevant passages else fall back to takeaways; respect the budget
    out_lines = [_HEADER]
    details: list[dict] = []
    used = 0
    for pi, p in enumerate(prereqs):
        title = p.get("title", "")
        kept = [c for c in candidates if c["pi"] == pi and c["gid"] in relevant]
        body: list[str] = []
        source = "none"
        if kept:
            source = "passages"
            for c in kept:
                snippet = c["text"].strip()[:800]
                t = _est_tokens(snippet)
                if used + t > settings.prereq_token_budget:
                    break
                used += t
                body.append(f'  "{snippet}"')
        if not kept:                                   # corrective fallback → curated takeaways
                                                       # (only when NO relevant passage exists — not
                                                       # merely when the budget was too full to fit one)
            tks = [t for t in (p.get("takeaways") or []) if t][:6]
            if tks:
                source = "takeaways(fallback)"
            for tk in tks:
                t = _est_tokens(tk)
                if used + t > settings.prereq_token_budget:
                    break
                used += t
                body.append(f"  • {tk}")
        if body:
            out_lines.append(f'\nFrom "{title}":')
            out_lines.extend(body)
        details.append({"prereq": title,
                        "candidates": sum(1 for c in candidates if c["pi"] == pi),
                        "kept": len(kept), "source": source})
        if used >= settings.prereq_token_budget:
            break

    block = "\n".join(out_lines) if len(out_lines) > 1 else ""
    return PrereqContext(block, details)
