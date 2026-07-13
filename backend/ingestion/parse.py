"""Markdown → heading-aware, token-sized chunks.

Splits on ATX headings (`#`..`####`), keeps each block's running heading breadcrumb, and
greedily packs blocks to ~`target` tokens (cap `max`). Fenced code blocks are never split:
an over-large code block is emitted whole and flagged `oversized` (checkpoints 1.10/4.3 need
the full code). Token counts use tiktoken `cl100k_base`.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

import tiktoken

_ENC = tiktoken.get_encoding("cl100k_base")
_HEADING = re.compile(r"^(#{1,4})\s+(.*\S)\s*$")
_FENCE = re.compile(r"^\s*(```|~~~)")


def _tok(text: str) -> int:
    return len(_ENC.encode(text))


def slugify(text: str) -> str:
    """Lowercase, non-alphanumerics → single underscore (used for course/session ids).

    Accented latin is transliterated first (NFKD + drop combining marks) so `Café` → `cafe`
    rather than losing the letter. A name with no ASCII-alphanumerics at all (e.g. non-latin
    scripts) would otherwise strip to an empty id — fall back to a stable hash-based slug.
    """
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "_", ascii_text.lower()).strip("_")
    if not slug:
        import hashlib
        slug = "item_" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]
    return slug


@dataclass
class Chunk:
    text: str
    chunk_index: int
    heading_path: str
    token_count: int
    oversized: bool = False


@dataclass
class _Block:
    heading_path: str
    text: str
    has_code: bool


# Leading H1s that are section headings, not the session's name → fall back to the filename.
_GENERIC_TITLES = {
    "introduction", "overview", "summary", "conclusion", "prerequisites", "objectives",
    "learning objectives", "getting started", "recap", "agenda", "welcome", "contents",
    "table of contents", "what we will build", "what you will learn",
}
# Tokens to render with correct casing when humanizing a filename slug.
_ACRONYMS = {
    "llm": "LLM", "llms": "LLMs", "ai": "AI", "mcp": "MCP", "rag": "RAG", "ui": "UI",
    "ux": "UX", "api": "API", "tts": "TTS", "oauth": "OAuth", "sql": "SQL", "css": "CSS",
    "html": "HTML", "js": "JS", "http": "HTTP", "sdk": "SDK", "id": "ID", "pdf": "PDF",
    "csv": "CSV", "json": "JSON", "crew": "Crew", "f5": "F5", "n8n": "n8n",
}


def humanize_title(slug: str) -> str:
    """`mastering_ai_audio_part_1` → `Mastering AI Audio Part 1` (acronym-aware)."""
    words = []
    for w in slug.replace("-", "_").split("_"):
        if not w:
            continue
        words.append(_ACRONYMS.get(w.lower(), w if w.isdigit() else w.capitalize()))
    return " ".join(words)


def extract_title(md_text: str, fallback_slug: str) -> str:
    """The first non-generic H1; else an acronym-aware humanized filename.

    Files that open with a `# Introduction` (or similar section heading) would otherwise be
    titled "Introduction" — so generic leading H1s are skipped in favour of the filename.
    """
    in_fence = False
    for line in md_text.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue  # a `# comment` inside a code fence is not a heading
        m = _HEADING.match(line)
        if m and len(m.group(1)) == 1:
            title = m.group(2).strip()
            # A non-generic first H1 is the title; a generic one (e.g. "Introduction")
            # means the real name is only in the filename — don't grab a later section.
            if title.lower().strip(" :") in _GENERIC_TITLES:
                break
            return title
    return humanize_title(fallback_slug)


def derive_outcomes(md_text: str) -> list[str]:
    """Best-effort outcomes from H2 section headings (used when curriculum has none)."""
    out: list[str] = []
    in_fence = False
    for line in md_text.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING.match(line)
        if m and len(m.group(1)) == 2:
            title = m.group(2).strip()
            if title.lower() not in {"introduction", "summary", "conclusion"}:
                out.append(title)
    # de-dup, keep order, cap
    seen: set[str] = set()
    uniq = [o for o in out if not (o in seen or seen.add(o))]
    return uniq[:12]


def _segment(md_text: str) -> list[_Block]:
    """Split into blocks at heading boundaries, tracking the heading breadcrumb."""
    blocks: list[_Block] = []
    stack: list[tuple[int, str]] = []  # (level, title)
    cur_lines: list[str] = []
    cur_path = ""
    in_fence = False

    def flush() -> None:
        nonlocal cur_lines
        text = "\n".join(cur_lines).strip()
        if text:
            blocks.append(_Block(cur_path, text, "```" in text or "~~~" in text))
        cur_lines = []

    for line in md_text.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            cur_lines.append(line)
            continue
        m = None if in_fence else _HEADING.match(line)
        if m:
            flush()
            level, title = len(m.group(1)), m.group(2).strip()
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, title))
            cur_path = " > ".join(t for _, t in stack)
            cur_lines.append(line)
        else:
            cur_lines.append(line)
    flush()
    return blocks


def _split_long_prose(text: str, max_toks: int, overlap_toks: int) -> list[str]:
    """Split prose that exceeds `max` on paragraph boundaries, carrying a small overlap."""
    paras = re.split(r"\n\s*\n", text)
    chunks: list[str] = []
    cur: list[str] = []
    cur_tok = 0
    for p in paras:
        pt = _tok(p)
        if cur and cur_tok + pt > max_toks:
            chunks.append("\n\n".join(cur))
            tail = cur[-1]
            cur = [tail] if _tok(tail) <= overlap_toks else []
            cur_tok = _tok(tail) if cur else 0
        cur.append(p)
        cur_tok += pt
    if cur:
        chunks.append("\n\n".join(cur))
    return chunks


def chunk_markdown(md_text: str, *, target: int, max_: int, overlap: int) -> list[Chunk]:
    chunks: list[Chunk] = []

    def emit(text: str, path: str, oversized: bool = False) -> None:
        text = text.strip()
        if text:
            chunks.append(Chunk(text, len(chunks), path, _tok(text), oversized))

    parts: list[str] = []
    parts_path = ""
    parts_tok = 0

    def flush_parts() -> None:
        nonlocal parts, parts_path, parts_tok
        if parts:
            emit("\n\n".join(parts), parts_path)
            parts, parts_path, parts_tok = [], "", 0

    for block in _segment(md_text):
        bt = _tok(block.text)
        if bt > max_:
            flush_parts()
            if block.has_code:
                emit(block.text, block.heading_path, oversized=True)  # never split code
            else:
                for piece in _split_long_prose(block.text, max_, overlap):
                    emit(piece, block.heading_path)
            continue
        if parts and parts_tok + bt > max_:
            flush_parts()
        if not parts:
            parts_path = block.heading_path
        parts.append(block.text)
        parts_tok += bt
        if parts_tok >= target:
            flush_parts()
    flush_parts()
    return chunks
