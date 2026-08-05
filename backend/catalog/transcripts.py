"""Fetch session transcripts and reduce SRT to plain prose.

**Why this runs at import time and not lazily.** The 44 `session_transcript` links are presigned S3
URLs with `X-Amz-Expires=604800`, signed when the export was generated. They stop working roughly seven
days later. Storing the URL alone would persist a link that is already dying — so the text is fetched
now and the URL kept only for provenance. A transcript missed in this window cannot be recovered from
the export at all; it needs a fresh one from the portal.

Failure is never fatal. A dead or slow URL records `fetch_status` (`expired` / `error`) with
`text = NULL` and adds a warning naming the session, so the import completes and the gap is visible in
`catalog_import_runs.warnings` instead of silently looking like "this session has no transcript".

SRT → prose: drop the cue indices and `00:00:14,760 --> 00:00:19,400` timing lines, then join the
remaining caption lines with spaces. Consecutive duplicate lines are collapsed, because rolling-caption
exports repeat a line across cues and would otherwise triple the token count of the same sentence.
"""
from __future__ import annotations

import logging
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

import httpx

from backend.agent.sources.base import USER_AGENT, is_safe_public_url

logger = logging.getLogger(__name__)

# "00:00:14,760 --> 00:00:19,400" (also accepts the WebVTT '.' millisecond separator)
_TIMING = re.compile(r"^\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}\s*-->\s*\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}")
_CUE_INDEX = re.compile(r"^\d+$")
_TAGS = re.compile(r"</?[cvibu][^>]*>")          # WebVTT inline tags, if any slip in

DEFAULT_TIMEOUT = 30.0
DEFAULT_RETRIES = 2
DEFAULT_WORKERS = 8


def quiet_http_logging() -> None:
    """Stop httpx INFO logging from echoing full presigned URLs.

    `X-Amz-Signature` in these URLs is a bearer credential granting read access for seven days, and
    httpx logs the whole request line at INFO. Call this from any entry point that fetches, so logs
    carry the object path (see `redact`) and never the signature.
    """
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def redact(url: str) -> str:
    """A URL safe to log: path only, query string (and its signature) dropped."""
    return (url or "").split("?", 1)[0]


@dataclass
class FetchResult:
    """Outcome of one presigned GET. Shared by transcripts and coding assets."""
    url: str
    status: str                     # ok | expired | error | blocked
    detail: str = ""
    content: bytes = b""
    content_type: str = ""

    @property
    def ok(self) -> bool:
        return self.status == "ok"


@dataclass
class TranscriptResult:
    url: str
    text: str | None
    status: str          # ok | expired | error | blocked
    detail: str = ""
    raw_bytes: int = 0


def strip_srt(body: str) -> str:
    """SRT/VTT → plain prose."""
    lines: list[str] = []
    for line in body.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        stripped = line.strip()
        if not stripped or stripped == "WEBVTT":
            continue
        if _CUE_INDEX.match(stripped) or _TIMING.match(stripped):
            continue
        cleaned = _TAGS.sub("", stripped).strip()
        if not cleaned:
            continue
        if lines and lines[-1] == cleaned:      # rolling captions repeat the same line across cues
            continue
        lines.append(cleaned)
    return " ".join(lines).strip()


def fetch_bytes(url: str, *, timeout: float = DEFAULT_TIMEOUT,
                retries: int = DEFAULT_RETRIES) -> FetchResult:
    """GET one presigned URL, classifying failures so warnings are actionable.

    Note these URLs are signed for GET only — a HEAD returns 403 regardless of expiry, so size cannot
    be probed before downloading.
    """
    if not is_safe_public_url(url):
        return FetchResult(url, "blocked", "URL is not a safe public http(s) URL")

    last_detail = ""
    for _attempt in range(retries + 1):
        try:
            response = httpx.get(url, timeout=timeout, follow_redirects=True,
                                 headers={"User-Agent": USER_AGENT})
        except Exception as exc:
            last_detail = f"{type(exc).__name__}: {exc}"
            continue
        if response.status_code == 200:
            return FetchResult(url, "ok", "", response.content,
                               response.headers.get("Content-Type", ""))
        # S3 answers 403 AccessDenied once the presigned signature has lapsed.
        if response.status_code == 403:
            expired = "expired" in response.text.lower() or "AccessDenied" in response.text
            return FetchResult(url, "expired" if expired else "error",
                               f"HTTP 403{' (presigned URL expired)' if expired else ''}")
        if response.status_code == 404:
            return FetchResult(url, "error", "HTTP 404 — object missing")
        last_detail = f"HTTP {response.status_code}"
        if response.status_code < 500:
            break                                  # a 4xx will not fix itself on retry
    return FetchResult(url, "error", last_detail or "unknown failure")


def fetch_transcript(url: str, *, timeout: float = DEFAULT_TIMEOUT,
                     retries: int = DEFAULT_RETRIES) -> TranscriptResult:
    """Fetch one transcript and reduce it to prose."""
    result = fetch_bytes(url, timeout=timeout, retries=retries)
    if not result.ok:
        return TranscriptResult(url, None, result.status, result.detail)
    body = result.content.decode("utf-8", errors="replace")
    text = strip_srt(body)
    if not text:
        return TranscriptResult(url, None, "error", "fetched but no caption text",
                                len(result.content))
    return TranscriptResult(url, text, "ok", "", len(result.content))


def fetch_many(urls: list[str], *, timeout: float = DEFAULT_TIMEOUT,
               retries: int = DEFAULT_RETRIES,
               workers: int = DEFAULT_WORKERS) -> dict[str, TranscriptResult]:
    """Fetch transcripts concurrently, de-duplicated by URL. Returns `{url: result}`."""
    unique = list(dict.fromkeys(u for u in urls if u))
    if not unique:
        return {}
    quiet_http_logging()
    with ThreadPoolExecutor(max_workers=min(workers, len(unique))) as pool:
        results = pool.map(
            lambda u: fetch_transcript(u, timeout=timeout, retries=retries), unique
        )
        out = dict(zip(unique, results))
    ok = sum(1 for r in out.values() if r.status == "ok")
    logger.info("transcripts: %d/%d fetched (%d chars total)",
                ok, len(out), sum(len(r.text or "") for r in out.values()))
    for url, result in out.items():
        if result.status != "ok":
            logger.warning("transcript %s → %s (%s)", redact(url), result.status, result.detail)
    return out


if __name__ == "__main__":   # smoke test: python -m backend.catalog.transcripts
    import glob
    import json
    from collections import Counter

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    found: list[str] = []
    for path in sorted(glob.glob("gen-ai-course-data/*.json")):
        for course in json.loads(open(path, encoding="utf-8").read()):
            for topic in course.get("topics") or []:
                for unit in topic.get("units") or []:
                    for content in unit.get("contents") or []:
                        if (content.get("session_transcript") or "").strip():
                            found.append(content["session_transcript"])
    print(f"{len(found)} transcript URLs in the export")
    results = fetch_many(found)
    print("status:", dict(Counter(r.status for r in results.values())))
    chars = [len(r.text or "") for r in results.values() if r.status == "ok"]
    if chars:
        print(f"chars: total={sum(chars):,} min={min(chars):,} max={max(chars):,}")
