"""Best-effort Google-Slides text extraction for the content-audit workflow (Feature 12).

Slides in the catalog are stored only as Google-Slides *pubembed* URLs (`catalog_session_sources`,
`source_type='slides'`) with NO extractable body text — the importer leaves `text` NULL because
`/pubembed` renders images/JS, not clean text. The user asked the audit to fetch + extract slide text
so slides can be audited like reading material. That extraction is inherently fragile, so this module
is deliberately fail-open: it returns whatever readable text it can and an empty string otherwise, and
always reports URL liveness so the audit can at least flag a dead deck + its title.

Published Google Slides embed the deck's text as JSON inside the page (a large `viewerData`/DATA blob
of text runs). We fetch the page and pull readable strings from that blob; if that yields nothing we
fall back to plain tag-stripped text. Either way the caller degrades to title-only when we return "".
"""
from __future__ import annotations

import logging
import re
from typing import Optional

from backend.agent.sources.base import polite_get

_log = logging.getLogger(__name__)

# Readable-string heuristic: a run of letters/spaces/basic punctuation of reasonable length, as it
# appears (JSON-escaped) inside the embedded slide data blob.
_STRING = re.compile(r'"((?:[^"\\]|\\.){6,})"')
_TAG = re.compile(r"<[^>]+>")
_SCRIPT_STYLE = re.compile(r"<(script|style)\b.*?</\1>", re.IGNORECASE | re.DOTALL)


def _looks_readable(s: str) -> bool:
    """A candidate slide-text string: mostly letters + spaces, has a couple of words, not a token/URL."""
    s = s.strip()
    if len(s) < 6 or len(s) > 400:
        return False
    if s.startswith(("http", "//", "AIza", "data:", "g_")) or "/" in s[:12]:
        return False
    letters = sum(c.isalpha() or c.isspace() for c in s)
    if letters / max(len(s), 1) < 0.7:
        return False
    return " " in s.strip()          # at least two words → real text, not an id/enum


def _unescape(s: str) -> str:
    return (s.replace("\\n", " ").replace("\\t", " ").replace('\\"', '"')
            .replace("\\/", "/").replace("\\u003c", "<").replace("\\u003e", ">")
            .replace("\\u0026", "&"))


def extract_slide_text(url: str, *, max_chars: int = 8000) -> str:
    """Return best-effort readable text for a Google-Slides pubembed URL, or "" if none.

    Never raises — a fetch/parse failure returns "" so the caller degrades to title-only."""
    try:
        resp = polite_get(url, timeout=20.0, retries=1)
    except Exception as exc:            # pragma: no cover - network dependent
        _log.warning("slide fetch raised (%s) for %s", type(exc).__name__, url)
        return ""
    if resp is None or resp.status_code != 200:
        return ""
    html = resp.text or ""

    # 1) Pull readable strings out of the embedded slide-data blob (the reliable path for /pubembed).
    seen: set[str] = set()
    parts: list[str] = []
    for m in _STRING.finditer(html):
        cand = _unescape(m.group(1)).strip()
        if _looks_readable(cand):
            key = cand.lower()
            if key not in seen:
                seen.add(key)
                parts.append(cand)
    text = "\n".join(parts).strip()

    # 2) Fallback: strip tags from the rendered HTML (weak for JS pages, but non-empty sometimes).
    if len(text) < 40:
        stripped = _TAG.sub(" ", _SCRIPT_STYLE.sub(" ", html))
        stripped = re.sub(r"\s+", " ", stripped).strip()
        if len(stripped) > len(text):
            text = stripped

    return text[:max_chars]


def slide_is_live(url: str) -> Optional[bool]:
    """True/False for URL liveness (HTTP 200), or None if we couldn't tell. Never raises."""
    try:
        resp = polite_get(url, timeout=15.0, retries=1)
    except Exception:                   # pragma: no cover - network dependent
        return None
    if resp is None:
        return None
    return resp.status_code == 200
