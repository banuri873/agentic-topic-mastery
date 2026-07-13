"""Content endpoints — list courses/sessions, view a session, upload a new one.

FastAPI port of the former Flask blueprint. Upload accepts multipart form-data (a `.md` file or a
pasted `text` field) — the shape the React `uploadSession(formData)` client sends. Endpoints are sync
`def` so the sync store/ingestion calls run in Starlette's threadpool. Upload reuses the ingestion
parser and stores the new session WITHOUT embeddings by default (`put_chunk(embed=False)`).
"""
from __future__ import annotations

from fastapi import APIRouter, File, Form, Request, UploadFile

from backend.api.schemas import ApiError
from backend.ingestion.parse import chunk_markdown, derive_outcomes, extract_title, slugify
from backend.memory import (
    app_store, clear_session_content, get_source, list_courses, list_sessions,
    put_chunk, put_outcomes, put_source,
)
from backend.settings import settings

router = APIRouter(prefix="/api/content")


@router.get("/courses")
def courses():
    return {"courses": list_courses(app_store())}


@router.get("/sessions")
def sessions(course: str = ""):
    course = (course or "").strip()
    if not course:
        raise ApiError("course is required", "missing_course", 400)
    return {"sessions": list_sessions(app_store(), course)}


@router.get("/session")
def session(course: str = "", session: str = ""):
    course = (course or "").strip()
    sess = (session or "").strip()
    if not course or not sess:
        raise ApiError("course and session are required", "missing_params", 400)
    data = get_source(app_store(), course, sess)
    if data is None:
        raise ApiError("session not found", "not_found", 404)
    return data


def _truthy(v) -> bool:
    return str(v).strip().lower() in ("1", "true", "yes", "on")


@router.post("/upload", status_code=201)
def upload(
    request: Request,
    course: str = Form(""),
    session: str = Form(""),
    session_title: str = Form(""),
    replace: str = Form(""),
    text: str = Form(""),
    file: UploadFile | None = File(None),
):
    """Upload a session as a .md file or pasted text.

    `replace` truthy → UPDATE: clear old chunks first (no orphans) and EMBED the new material so it's
    immediately searchable. New session (default) → stored WITHOUT embeddings (instant + viewable).
    """
    # Oversized uploads are rejected up-front by the Content-Length middleware in main.py (the body
    # is never read here). `request` is kept for that guard's routing + future per-request needs.
    course = (course or "").strip()
    sess_in = (session or "").strip()
    title_in = (session_title or "").strip()
    replace_b = _truthy(replace or "")

    filename = ""
    body_text = ""
    if file is not None and file.filename:
        filename = file.filename
        body_text = file.file.read().decode("utf-8", errors="replace")   # .file is sync file-like
    else:
        body_text = text or ""

    if not course:
        raise ApiError("course is required", "missing_course", 400)
    if not body_text.strip():
        raise ApiError("no content provided (file or text)", "empty_content", 400)

    course = slugify(course)
    file_stem = filename.rsplit(".", 1)[0] if filename else ""
    stem = sess_in or title_in or file_stem
    if not stem:
        raise ApiError("session name could not be determined", "missing_session", 400)
    session_id = slugify(stem)
    session_title_out = title_in or extract_title(body_text, session_id)
    outcomes = derive_outcomes(body_text)

    chunks = chunk_markdown(
        body_text,
        target=settings.chunk_target,
        max_=settings.chunk_max,
        overlap=settings.chunk_overlap,
    )
    store = app_store()
    cleared = clear_session_content(store, course, session_id) if replace_b else 0
    written = 0
    for ch in chunks:
        if put_chunk(
            store, course, session_id,
            text=ch.text, chunk_index=ch.chunk_index,
            heading_path=ch.heading_path, token_count=ch.token_count,
            session_title=session_title_out, module="", embed=replace_b,
        ):
            written += 1
    put_outcomes(
        store, course, session_id,
        session_title=session_title_out, module="", outcomes=outcomes, confidence="derived",
    )
    put_source(store, course, session_id, text=body_text, session_title=session_title_out, module="")

    return {
        "course": course,
        "session": session_id,
        "session_title": session_title_out,
        "chunks": written,
        "cleared": cleared,
        "embedded": replace_b,
        "replaced": replace_b,
    }
