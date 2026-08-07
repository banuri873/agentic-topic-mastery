"""Entity investigator + cache-backed tools for the content-audit workflow (Feature 12).

This is the ONE place in the app where the LLM directs its own tool use (`bind_tools` + a manual
ReAct loop). It answers a single, reusable question: **is this ENTITY (a tool/model/library/API/version)
current, deprecated, or unclear — per authoritative docs?** Judging the *portal content* is a separate,
always-fresh step (`audit.judge_items`); this module only produces the reusable external fact.

Two tools are exposed to the model, both **cache-backed** (Postgres store) so the same doc/search
isn't re-fetched every run — the reuse is of the EXTERNAL source-of-truth only:
  * ``search_docs(query)`` — Tavily, official-docs allowlist preferred; results cached by query.
  * ``fetch_doc(url)``     — polite HTTP GET (SSRF-guarded); page text cached by URL.
A per-investigation ``force_refresh`` context flag bypasses those caches.

``investigate(entity, ...)`` runs the bounded loop and returns a currency fact
`{verdict: current|deprecated|uncertain, reason, source_urls, evidence, confidence, consulted}`. On any
error/timeout it fails open to ``uncertain`` (never crashes the run — the A5 principle from `prereq_crag`).
"""
from __future__ import annotations

import logging
import re
from concurrent.futures import ThreadPoolExecutor, TimeoutError as _FuturesTimeout
from contextvars import ContextVar
from typing import Any, Dict, List

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from pydantic import BaseModel, Field

from backend.agent.llm import fill, get_audit_llm, load_prompt
from backend.agent.sources.base import domain, polite_get
from backend.memory import (
    app_store, get_cached_doc, get_cached_search, iso_age_days, put_cached_doc, put_cached_search,
)
from backend.settings import settings

_log = logging.getLogger(__name__)

# Per-investigation flag (thread-local via ContextVar): when true, tools skip the cache and re-fetch.
# Set at the top of `_run_investigation`, which runs in the same worker thread as its tool calls.
_force_refresh: ContextVar[bool] = ContextVar("audit_force_refresh", default=False)


# ── HTML → text ───────────────────────────────────────────────────────────────────
_TAG = re.compile(r"<[^>]+>")
_SCRIPT_STYLE = re.compile(r"<(script|style)\b.*?</\1>", re.IGNORECASE | re.DOTALL)
_WS = re.compile(r"[ \t\r\f\v]+")
_NL = re.compile(r"\n{3,}")
_URL = re.compile(r"https?://[^\s\)\]]+")


def _html_to_text(html: str) -> str:
    txt = _SCRIPT_STYLE.sub(" ", html or "")
    txt = _TAG.sub(" ", txt)
    for a, b in (("&nbsp;", " "), ("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&#39;", "'")):
        txt = txt.replace(a, b)
    txt = _WS.sub(" ", txt)
    txt = _NL.sub("\n\n", txt)
    return txt.strip()


# ── Tavily search ─────────────────────────────────────────────────────────────────
def _tavily_client():
    from tavily import TavilyClient
    return TavilyClient(api_key=settings.tavily_api_key)


def _raw_search(client, query: str, include_domains: List[str] | None = None) -> List[dict]:
    try:
        kw: Dict[str, Any] = dict(query=query, max_results=settings.audit_tavily_max_results,
                                  search_depth="basic", include_raw_content=False)
        if include_domains:
            kw["include_domains"] = include_domains
        resp = client.search(**kw)
        return resp.get("results") or []
    except Exception as exc:                        # pragma: no cover - network dependent
        _log.warning("audit tavily search failed (%s)", type(exc).__name__)
        return []


def _fresh(cached: dict | None) -> bool:
    return bool(cached) and iso_age_days(cached.get("fetched_at", "")) < settings.audit_doc_cache_ttl_days


def search_docs_impl(query: str) -> str:
    """Search authoritative docs for a query (official-docs allowlist first), CACHE-BACKED.

    Returns a formatted `[n] title — url` + snippet string. Reuses a fresh cached result set unless the
    current investigation set force_refresh."""
    store = app_store()
    if not _force_refresh.get():
        cached = get_cached_search(store, query)
        if _fresh(cached) and cached.get("blob"):
            return "(cached) " + cached["blob"]
    if not settings.tavily_api_key:
        return "SEARCH_UNAVAILABLE: no Tavily API key configured; rely on your own knowledge (low confidence)."
    client = _tavily_client()
    allow = settings.audit_source_allowlist or None
    seen: set[str] = set()
    results: List[dict] = []
    for r in _raw_search(client, query, include_domains=allow):        # official-docs-preferred pass
        u = r.get("url") or ""
        if u and u not in seen:
            seen.add(u); results.append(r)
    if len(results) < 3:                                               # broad pass fills in
        for r in _raw_search(client, query):
            u = r.get("url") or ""
            if u and u not in seen:
                seen.add(u); results.append(r)
    if not results:
        return "NO_RESULTS: nothing found; refine the query or rely on your own knowledge (low confidence)."
    lines: List[str] = []
    for i, r in enumerate(results, 1):
        url = r.get("url") or ""
        title = (r.get("title") or "").strip()
        official = "  [official-docs]" if any(domain(url) == d or domain(url).endswith("." + d)
                                              for d in (settings.audit_source_allowlist or [])) else ""
        snippet = " ".join((r.get("content") or "").split())[:300]
        lines.append(f"[{i}] {title} — {url}{official}\n{snippet}")
    blob = "\n\n".join(lines)
    put_cached_search(store, query, [r.get("url") or "" for r in results], blob=blob)
    return blob


def fetch_doc_impl(url: str) -> str:
    """Fetch ONE page's readable text (truncated), CACHE-BACKED + SSRF-guarded."""
    store = app_store()
    if not _force_refresh.get():
        cached = get_cached_doc(store, url)
        if _fresh(cached):
            return "(cached) " + (cached.get("text") or "")[:6000]
    resp = polite_get(url, timeout=20.0, retries=1)
    if resp is None:
        return f"FETCH_BLOCKED: {url} is not a safe public URL or every attempt failed."
    if resp.status_code != 200:
        return f"FETCH_ERROR: {url} returned HTTP {resp.status_code}."
    text = _html_to_text(resp.text)
    if not text:
        return f"FETCH_EMPTY: {url} had no extractable text."
    put_cached_doc(store, url, text)
    return text[:6000]


@tool
def search_docs(query: str) -> str:
    """Search authoritative documentation and the web to check whether a tool, model, library, API, or
    version is current or deprecated. Prefer official docs. Use before judging."""
    return search_docs_impl(query)


@tool
def fetch_doc(url: str) -> str:
    """Fetch the readable text of one web page (e.g. an official docs page from search_docs) to read the
    details. Only http(s) public URLs."""
    return fetch_doc_impl(url)


_TOOLS = [search_docs, fetch_doc]
_TOOL_MAP = {"search_docs": search_docs, "fetch_doc": fetch_doc}
_VERDICTS = {"current", "deprecated", "uncertain"}


# ── The structured currency fact the investigator produces (about ONE entity) ─────
class _EntityVerdict(BaseModel):
    verdict: str = Field("uncertain", description="current | deprecated | uncertain")
    reason: str = Field("", description="One or two sentences in plain, non-technical language: what the docs say about this entity's status.")
    source_urls: List[str] = Field(default_factory=list, description="URLs of the authoritative evidence used.")
    evidence: str = Field("", description="A short verbatim quote/snippet from the authoritative source, if any.")
    confidence: float = Field(0.0, description="0..1 confidence in this verdict.")


def _run_investigation(entity: str, entity_type: str, context: str, force_refresh: bool) -> Dict[str, Any]:
    """The ReAct loop for ONE entity (runs inside a timeout in `investigate`)."""
    _force_refresh.set(bool(force_refresh))
    sys_prompt = fill(load_prompt("25_audit_verify"),
                      entity=entity, entity_type=entity_type or "unknown",
                      max_steps=str(settings.audit_verify_max_steps))
    user = (f"ENTITY TO CHECK: {entity}\nTYPE: {entity_type or 'unknown'}\n"
            f"HOW THE COURSE USES IT (context): {context or '(n/a)'}\n\n"
            "Investigate its current status with the tools, then stop and I'll ask for your verdict.")
    messages: List[Any] = [SystemMessage(content=sys_prompt), HumanMessage(content=user)]
    llm_tools = get_audit_llm().bind_tools(_TOOLS)

    consulted: List[Dict[str, Any]] = []
    steps = 0
    while steps < settings.audit_verify_max_steps:
        steps += 1
        ai = llm_tools.invoke(messages)
        messages.append(ai)
        calls = getattr(ai, "tool_calls", None) or []
        if not calls:
            break
        for call in calls:
            name = call.get("name"); args = call.get("args") or {}
            fn = _TOOL_MAP.get(name)
            try:
                out = fn.invoke(args) if fn is not None else f"UNKNOWN_TOOL: {name}"
            except Exception as exc:
                out = f"TOOL_ERROR ({name}): {type(exc).__name__}"
            if name == "search_docs":
                consulted.append({"type": "search", "query": str(args.get("query", "")),
                                  "urls": _URL.findall(str(out))[:8]})
            elif name == "fetch_doc":
                consulted.append({"type": "fetch", "url": str(args.get("url", ""))})
            messages.append(ToolMessage(content=str(out)[:8000], tool_call_id=call.get("id", name or "t")))

    messages.append(HumanMessage(content=(
        "Now return your verdict as structured output: is this entity current, deprecated, or uncertain? "
        "Give the reason, cite source_urls, and include a short evidence quote if you have one. Use "
        "'uncertain' if the docs did not clearly settle it — do not guess.")))
    v: _EntityVerdict = get_audit_llm().with_structured_output(_EntityVerdict).invoke(messages)
    verdict = (v.verdict or "uncertain").strip().lower()
    if verdict not in _VERDICTS:
        verdict = "uncertain"
    return {"entity": entity, "entity_type": entity_type, "verdict": verdict, "reason": v.reason,
            "source_urls": list(v.source_urls or []), "evidence": v.evidence,
            "confidence": float(v.confidence or 0.0), "consulted": consulted, "tool_steps": steps}


def investigate(entity: str, *, entity_type: str = "", context: str = "",
                force_refresh: bool = False) -> Dict[str, Any]:
    """Public entry: assess ONE entity's currency, bounded + fail-open (→ 'uncertain')."""
    def _uncertain(reason: str) -> Dict[str, Any]:
        return {"entity": entity, "entity_type": entity_type, "verdict": "uncertain", "reason": reason,
                "source_urls": [], "evidence": "", "confidence": 0.0, "consulted": [], "tool_steps": 0}
    try:
        with ThreadPoolExecutor(max_workers=1) as ex:
            return ex.submit(_run_investigation, entity, entity_type, context, force_refresh).result(
                timeout=settings.audit_verify_timeout)
    except _FuturesTimeout:
        _log.warning("audit investigator timed out after %ss for entity %s", settings.audit_verify_timeout, entity)
        return _uncertain(f"auto-verification timed out after {settings.audit_verify_timeout}s")
    except Exception as exc:
        _log.warning("audit investigator failed for entity %s (%s)", entity, type(exc).__name__)
        return _uncertain(f"auto-verification failed: {type(exc).__name__}")
