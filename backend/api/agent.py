"""Agent endpoints — start a generation run, stream its progress (SSE), resume the human gate,
and read the result. Runs execute in background threads; progress flows through the event bus.

FastAPI port of the former Flask blueprint. Endpoints are sync `def` (Starlette runs them in its
threadpool) so the sync store/DB/LLM run-lifecycle calls in `backend.agent.run` are reused unchanged.
"""
from __future__ import annotations

import json
import os

from fastapi import APIRouter, Depends, Query
from fastapi.responses import FileResponse, StreamingResponse

from backend.agent.coordinator import KEEPALIVE, get_coordinator
from backend.agent.cost import key_usage, usd_to_inr_rate
from backend.agent.improve import improve_question
from backend.agent.run import (
    get_interrupt_payload, get_result, is_live, recover_run, request_stop, resume_run, start_run,
)
from backend.agent.storage import get_run_owner, list_runs, record_gate_decision, set_run_status
from backend.api.auth import require_user
from backend.api.schemas import ApiError, ImproveBody, ResumeBody, RunBody
from backend.ingestion.parse import slugify
from backend.settings import settings

router = APIRouter(prefix="/api/agent")

WORKFLOWS = ("classroom_quiz", "mcq_practice", "module_quiz", "mock_interview", "content_audit")

# Server-side ceiling on how many runs /runs will return. The History page requests exactly this
# many (mirrored as MAX_RUNS in frontend/src/lib/api.js) and tells the user when it's truncated, so
# keep the two in sync — this is the authoritative cap.
MAX_RUNS_LIMIT = 500


def _authorize_run(run_id: str, user: dict) -> None:
    """Per-user ownership: a run may only be accessed by the user who started it — unless the caller
    is an admin (ADMIN_EMAILS), who sees all. Legacy runs with no recorded owner are admin-only."""
    if settings.is_admin(user.get("email")):
        return
    owner = get_run_owner(run_id)
    if owner != user.get("email"):
        raise ApiError("not found", "not_found", 404)   # 404, not 403: don't reveal others' run ids


@router.post("/run", status_code=201)
def run(body: RunBody, user: dict = Depends(require_user)):
    # slugify matches how upload stores course/session ids (parse.slugify) and strips any path-
    # traversal characters before these reach get_source / the export file paths.
    course = slugify((body.course or "").strip())
    workflow = (body.workflow or "classroom_quiz").strip()
    if not course:
        raise ApiError("course is required", "missing_params", 400)
    if workflow not in WORKFLOWS:
        raise ApiError(f"workflow must be one of {WORKFLOWS}", "invalid_workflow", 400)
    # Optional reviewer-set target count (Feature F) — multiples of 5, 0 = agent decides.
    try:
        target_count = int(body.target_outcome_count or 0)
    except (TypeError, ValueError):
        raise ApiError("target_outcome_count must be an integer", "invalid_params", 400)
    if target_count < 0 or (target_count and target_count % 5 != 0):
        raise ApiError("target_outcome_count must be 0 or a positive multiple of 5", "invalid_params", 400)
    if workflow == "module_quiz":
        # Merge several selected sessions; the reviewer-typed module_name is the run/export identity.
        sessions = [slugify(s) for s in (body.sessions or []) if isinstance(s, str) and s.strip()]
        module_name = (body.module_name or "").strip()
        session = slugify(module_name)
        if not sessions:
            raise ApiError("sessions are required for a module quiz", "missing_params", 400)
        if not session:
            raise ApiError("module_name is required for a module quiz", "missing_params", 400)
        run_id = start_run(course, session, workflow, sessions=sessions, module_name=module_name,
                           target_outcome_count=target_count, user_email=user["email"])
        return {"run_id": run_id}
    if workflow == "mock_interview":
        sessions = [slugify(s) for s in (body.sessions or []) if isinstance(s, str) and s.strip()]
        topic_name = (body.topic_name or "").strip()
        session = slugify(topic_name)
        if not sessions:
            raise ApiError("sessions are required for a mock interview", "missing_params", 400)
        if not session:
            raise ApiError("topic_name is required for a mock interview", "missing_params", 400)
        run_id = start_run(course, session, workflow, sessions=sessions, topic_name=topic_name,
                           user_email=user["email"])
        return {"run_id": run_id}
    session = slugify((body.session or "").strip())
    if not session:
        raise ApiError("course and session are required", "missing_params", 400)
    # Optional editable split gate (Feature C) — classroom only; ignored by other workflows.
    custom_split = bool(body.custom_split) and workflow == "classroom_quiz"
    # Force-refresh the docs/evidence cache — content_audit only (Feature 12).
    force_refresh = bool(body.force_refresh) and workflow == "content_audit"
    run_id = start_run(course, session, workflow, target_outcome_count=target_count,
                       custom_split=custom_split, force_refresh=force_refresh, user_email=user["email"])
    return {"run_id": run_id}


@router.get("/exists")
def exists(course: str = "", session: str = "", workflow: str = "classroom_quiz",
           user: dict = Depends(require_user)):
    """Has THIS user already generated this (course, session)? Powers the pre-generate warning
    (Feature 6). Scoped per-user so one person's run doesn't warn another (admins see any)."""
    course = slugify((course or "").strip())
    session = slugify((session or "").strip())
    workflow = (workflow or "classroom_quiz").strip()
    if not course or not session:
        raise ApiError("course and session are required", "missing_params", 400)
    owner = None if settings.is_admin(user.get("email")) else user.get("email")
    rows = list_runs(limit=20, course=course, session=session, user_email=owner)
    done = next((r for r in rows
                 if r.get("status") == "done" and r.get("workflow", "classroom_quiz") == workflow), None)
    # Only surface downloadable zips when the user actually owns a finished run for this workflow
    # (the on-disk export dir is shared across users, so don't leak it on its own).
    zips = []
    if done is not None:
        sub = workflow if workflow in ("mcq_practice", "module_quiz", "mock_interview") else "classroom_quiz"
        base = os.path.join(settings.quizzes_dir, course, session, sub)
        zips = sorted(f for f in os.listdir(base) if f.endswith(".zip")) if os.path.isdir(base) else []
    return {
        "exists": done is not None,
        "zips": zips,
        "run_id": (done or {}).get("run_id"),
        "finished_at": (done or {}).get("finished_at"),
    }


@router.get("/stream/{run_id}")
def stream(run_id: str, user: dict = Depends(require_user)):
    """Server-Sent Events: history-so-far then live events until the run closes.

    Delivery is handled by the Coordinator (in-process queues, or Redis pub/sub across workers), so
    the SSE endpoint is transport-agnostic. `KEEPALIVE` ticks become SSE comments."""
    _authorize_run(run_id, user)   # EventSource sends the session cookie → owner/admin only
    def _gen():
        for item in get_coordinator().stream(run_id):
            if item is KEEPALIVE:
                yield ": keepalive\n\n"
            else:
                yield f"data: {json.dumps(item)}\n\n"
        yield f"data: {json.dumps({'node': 'stream', 'payload': {'done': True}})}\n\n"

    headers = {"Cache-Control": "no-cache", "X-Accel-Buffering": "no", "Connection": "keep-alive"}
    return StreamingResponse(_gen(), media_type="text/event-stream", headers=headers)


@router.post("/resume/{run_id}")
def resume(run_id: str, body: ResumeBody, user: dict = Depends(require_user)):
    _authorize_run(run_id, user)
    decisions = body.decisions
    if decisions is None:
        decisions = []
    # dict → outcome-review / custom-split gate (passed straight through); list → question gates.
    if isinstance(decisions, dict):
        record_gate_decision(run_id, user["email"], decisions)   # audit: who decided at this gate
        resume_run(run_id, decisions)
        return {"run_id": run_id, "resumed": True}
    if not isinstance(decisions, list):
        raise ApiError("decisions must be a list or an object", "bad_decisions", 400)
    # Every question gate keys its decisions by `qid`; reject a decision without a non-empty qid.
    if any(not isinstance(d, dict) or not isinstance(d.get("qid"), str) or not d["qid"] for d in decisions):
        raise ApiError("each decision must be an object with a non-empty 'qid'", "bad_decisions", 400)
    record_gate_decision(run_id, user["email"], decisions)   # audit: who decided at this gate
    resume_run(run_id, decisions)
    return {"run_id": run_id, "resumed": True}


@router.post("/improve/{run_id}")
def improve(run_id: str, body: ImproveBody, user: dict = Depends(require_user)):
    """Preview an LLM rewrite of ONE question from the reviewer's feedback (Feature 6)."""
    _authorize_run(run_id, user)
    question = body.question
    feedback = (body.feedback or "").strip()
    if not isinstance(question, dict):
        raise ApiError("question is required", "missing_question", 400)
    if not feedback:
        raise ApiError("feedback is required", "missing_feedback", 400)
    set_plan = (get_result(run_id).get("set_plan") or {})
    label = question.get("set_label") or ""
    set_text = (set_plan.get(label) or {}).get("text", "")
    if not set_text:
        set_text = "\n".join((sp or {}).get("text", "") for sp in set_plan.values())
    improved = improve_question(run_id, question, feedback, set_text)
    if improved is None:
        raise ApiError("couldn't produce a valid improvement — try rephrasing", "improve_failed", 422)
    gate = (body.gate or "").strip()
    payload = {"improved": improved.model_dump()}
    if gate in ("rubric", "variants"):
        try:
            from backend.agent.variants import score_improved
            sc = score_improved(run_id, improved, set_text, is_variant=(gate == "variants"))
            if sc:
                payload["score"] = {"band": sc.get("band"), "pass": sc.get("passed"),
                                    "points": sc.get("points"), "max_points": sc.get("max_points")}
        except Exception:
            pass   # band refresh is best-effort; the rewrite itself still returns
    return payload


@router.get("/download/{run_id}")
def download(run_id: str, set: str = Query(""), user: dict = Depends(require_user)):
    """Download a finished run's portal zip for a set (Feature 6)."""
    _authorize_run(run_id, user)
    set_name = set or ""
    exported = get_result(run_id).get("exported", []) or []
    entry = next((e for e in exported if e.get("set") == set_name), None) or (exported[0] if exported else None)
    zip_path = (entry or {}).get("zip")
    if not zip_path or not os.path.exists(zip_path):
        raise ApiError("export not found", "not_found", 404)
    return FileResponse(zip_path, filename=os.path.basename(zip_path), media_type="application/zip")


@router.post("/recover/{run_id}")
def recover(run_id: str, user: dict = Depends(require_user)):
    """Re-drive a stalled run from its last LangGraph checkpoint (Feature 4.1)."""
    _authorize_run(run_id, user)
    return {"run_id": run_id, **recover_run(run_id)}


@router.post("/dismiss/{run_id}")
def dismiss(run_id: str, user: dict = Depends(require_user)):
    """Mark a stalled/abandoned run terminal so it leaves the active list (Feature 5.2)."""
    _authorize_run(run_id, user)
    if is_live(run_id):
        raise ApiError("run is live", "run_live", 409)
    set_run_status(run_id, "dismissed", finished=True)
    return {"run_id": run_id, "dismissed": True}


@router.post("/pause/{run_id}")
def pause(run_id: str, user: dict = Depends(require_user)):
    """Signal a live run to stop at the next node boundary → `paused` (Feature 10)."""
    _authorize_run(run_id, user)
    return {"run_id": run_id, **request_stop(run_id, "pause")}


@router.post("/cancel/{run_id}")
def cancel(run_id: str, user: dict = Depends(require_user)):
    """Stop + abandon a run → `dismissed` (Feature 10)."""
    _authorize_run(run_id, user)
    if is_live(run_id):
        return {"run_id": run_id, **request_stop(run_id, "cancel")}
    set_run_status(run_id, "dismissed", finished=True)
    return {"run_id": run_id, "stopping": False, "live": False, "dismissed": True}


@router.get("/cost")
def cost():
    """Live OpenRouter key balance/usage for the header badge + live USD→INR (Feature 5.2/5.4)."""
    data = key_usage()
    if not data:
        return {"unavailable": True}
    return {**data, "usd_to_inr": usd_to_inr_rate()}


@router.get("/runs")
def runs(course: str | None = None, session: str | None = None, limit: int = 50,
         user: dict = Depends(require_user)):
    try:
        limit = min(int(limit), MAX_RUNS_LIMIT)
    except (TypeError, ValueError):
        limit = 50
    # Non-admins see only their own runs; admins (ADMIN_EMAILS) see everyone's.
    owner = None if settings.is_admin(user.get("email")) else user.get("email")
    rows = list_runs(limit=limit, course=course or None, session=session or None, user_email=owner)
    for r in rows:                       # mark which rows have a live driver thread (Feature 5.2)
        r["live"] = is_live(r["run_id"])
    return {"runs": rows}


@router.get("/run/{run_id}")
def result(run_id: str, user: dict = Depends(require_user)):
    _authorize_run(run_id, user)
    data = get_result(run_id)
    gate = get_interrupt_payload(run_id)
    if gate is not None:
        data["gate"] = gate
    return data
