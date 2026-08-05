"""Rescue the coding-question assets before their presigned URLs expire.

The export carries 206 asset links across three fields — `solutions[].boilerplate_code_s3_url` (70),
`student_boilerplate_code_s3_url` (70) and `solutions[].solution_answer_url` (66), 199 unique URLs.
They are presigned exactly like the transcripts and die on the same clock, so storing only the URL
would leave `raw JSONB` full of dead links: the *shape* of the data preserved and the *content* gone.

Nothing consumes these today — there is no coding workflow — so this is deliberate archival. Two
storage decisions follow from measuring rather than assuming:

* **Text assets (27 `.py` + 32 `.json`, 224 KB total) are stored inline** in `text`. Small enough that
  having them queryable in Postgres costs nothing.
* **Zips (140 files, 46 MB, largest 3.8 MB) are written to disk** and referenced by path + sha256.
  Putting 46 MB of BYTEA into Neon to serve no reader would be the wrong trade; the bytes are what
  matter, not their being in the database.

The download directory is git-ignored: 46 MB of zip does not belong in the repo. It is a **local**
archive — if this data matters long-term, copy the directory to durable storage.
"""
from __future__ import annotations

import hashlib
import logging
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlparse

from backend.catalog.transcripts import (
    DEFAULT_RETRIES, DEFAULT_TIMEOUT, DEFAULT_WORKERS, fetch_bytes, quiet_http_logging, redact,
)

logger = logging.getLogger(__name__)

DEFAULT_ASSET_DIR = Path("gen-ai-course-data/code-assets")

# Inline anything textual up to this size; beyond it, disk only. 256 KB clears the largest observed
# text asset (~35 KB) with room to spare while never inlining a zip.
INLINE_TEXT_MAX_BYTES = 256 * 1024
_TEXT_EXTENSIONS = {".py", ".json", ".txt", ".md", ".js", ".ts", ".java", ".c", ".cpp", ".sql", ".csv"}
_SAFE_NAME = re.compile(r"[^A-Za-z0-9._-]+")

# The three fields that carry an asset URL, and the asset_type recorded for each.
ASSET_FIELDS = (
    ("student_boilerplate_code_s3_url", "student_boilerplate_code", "content"),
    ("boilerplate_code_s3_url", "boilerplate_code", "solution"),
    ("solution_answer_url", "solution_answer", "solution"),
)


@dataclass
class QuestionAsset:
    question_id: str
    unit_id: str
    asset_type: str
    source_url: str
    file_name: str
    local_path: str | None = None
    text: str | None = None
    byte_size: int | None = None
    sha256: str | None = None
    content_type: str | None = None
    fetch_status: str = "not_fetched"
    detail: str = ""


def iter_asset_refs(unit: dict) -> list[tuple[str, str, str, str]]:
    """`(question_id, unit_id, asset_type, url)` for every asset link in a unit's contents.

    Only `contents[]` is walked: `exam_sections[]` holds objective questions, which carry no assets.
    """
    unit_id = unit.get("unit_id")
    refs: list[tuple[str, str, str, str]] = []
    for content in unit.get("contents") or []:
        question_id = content.get("question_id")
        if not question_id:
            continue
        for field_name, asset_type, location in ASSET_FIELDS:
            if location == "content":
                url = (content.get(field_name) or "").strip()
                if url:
                    refs.append((question_id, unit_id, asset_type, url))
            else:
                for solution in content.get("solutions") or []:
                    url = (solution.get(field_name) or "").strip()
                    if url:
                        refs.append((question_id, unit_id, asset_type, url))
    return refs


def file_name_for(url: str) -> str:
    """The object's own filename, sanitised. Presigned query strings are dropped."""
    name = unquote(Path(urlparse(url).path).name) or "asset"
    return _SAFE_NAME.sub("_", name)[:150]


def _looks_textual(file_name: str, content_type: str) -> bool:
    if Path(file_name).suffix.lower() in _TEXT_EXTENSIONS:
        return True
    return content_type.startswith("text/") or content_type in ("application/json",)


def fetch_assets(
    refs: list[tuple[str, str, str, str]], *,
    asset_dir: Path = DEFAULT_ASSET_DIR,
    timeout: float = DEFAULT_TIMEOUT,
    retries: int = DEFAULT_RETRIES,
    workers: int = DEFAULT_WORKERS,
) -> list[QuestionAsset]:
    """Download each unique URL once, then fan the result out to every question referencing it.

    199 unique URLs back 206 references, so de-duplicating avoids re-downloading shared boilerplate.
    """
    if not refs:
        return []
    quiet_http_logging()
    asset_dir.mkdir(parents=True, exist_ok=True)

    unique_urls = list(dict.fromkeys(url for *_rest, url in refs))
    with ThreadPoolExecutor(max_workers=min(workers, len(unique_urls))) as pool:
        fetched = dict(zip(
            unique_urls,
            pool.map(lambda u: fetch_bytes(u, timeout=timeout, retries=retries), unique_urls),
        ))

    # url -> the on-disk record, written once even when several questions share the asset
    stored: dict[str, dict] = {}
    for url, result in fetched.items():
        name = file_name_for(url)
        record: dict = {"file_name": name, "fetch_status": result.status, "detail": result.detail}
        if result.ok:
            digest = hashlib.sha256(result.content).hexdigest()
            # sha256 prefix keeps same-named files from different questions apart
            path = asset_dir / f"{digest[:12]}_{name}"
            if not path.exists():
                path.write_bytes(result.content)
            record.update({
                "local_path": str(path), "byte_size": len(result.content), "sha256": digest,
                "content_type": result.content_type,
            })
            if (_looks_textual(name, result.content_type)
                    and len(result.content) <= INLINE_TEXT_MAX_BYTES):
                record["text"] = result.content.decode("utf-8", errors="replace")
        else:
            logger.warning("asset %s → %s (%s)", redact(url), result.status, result.detail)
        stored[url] = record

    assets = [
        QuestionAsset(question_id=qid, unit_id=uid, asset_type=atype, source_url=url,
                      **stored[url])
        for qid, uid, atype, url in refs
    ]
    ok = sum(1 for a in assets if a.fetch_status == "ok")
    inlined = sum(1 for a in assets if a.text is not None)
    total_bytes = sum({a.sha256: a.byte_size or 0 for a in assets if a.sha256}.values())
    logger.info("code assets: %d/%d references fetched (%d unique, %d inlined as text, %.1f MB on disk)",
                ok, len(assets), len(unique_urls), inlined, total_bytes / 1024 / 1024)
    return assets


if __name__ == "__main__":   # python -m backend.catalog.code_assets
    import glob
    import json
    from collections import Counter

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    all_refs: list[tuple[str, str, str, str]] = []
    for path_str in sorted(glob.glob("gen-ai-course-data/*.json")):
        for course in json.loads(Path(path_str).read_text(encoding="utf-8")):
            for topic in course.get("topics") or []:
                for unit_doc in topic.get("units") or []:
                    all_refs.extend(iter_asset_refs(unit_doc))
    print(f"{len(all_refs)} asset references, {len({r[3] for r in all_refs})} unique URLs")
    print("by type:", dict(Counter(r[2] for r in all_refs)))
    results = fetch_assets(all_refs)
    print("status:", dict(Counter(a.fetch_status for a in results)))
    print("inlined as text:", sum(1 for a in results if a.text is not None))
