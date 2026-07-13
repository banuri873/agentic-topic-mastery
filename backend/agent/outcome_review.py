"""Outcome-review gate (Feature F.2) — shared across classroom / practice / module.

After the per-workflow plan node derives the learning outcomes (into `pending_outcomes`, keyed by
scope — classroom "set_a"/"set_b", practice "pool", module "module"), the run pauses here so the
reviewer can **edit / add / remove** outcomes and optionally **request an LLM re-plan** for more or
different ones. Only after they confirm does generation proceed.

Topology (per workflow), all sharing these three nodes:
    … → <plan node> → outcome_gate → {replan_outcomes → outcome_gate}*  → apply_outcomes → <generate>

`outcome_gate` is a real interrupt node (re-runs from the top on resume, like every other gate), so
the planning it reviews lives in the separate, already-committed plan node — never re-run on resume.
"""
from __future__ import annotations

from typing import Any, Dict, List

from langgraph.types import interrupt

from backend.agent.cancellation import check_stop
from backend.agent.events import emit, flush_events
from backend.agent.llm import fill, get_critic_llm, load_prompt
from backend.agent.nodes import _PlanResult, fit_count
from backend.agent.provenance import traced
from backend.domain.state import MAX_REPLAN_ROUNDS


def outcome_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """👤 Outcome-review gate. Shows the planned outcomes per scope; resumes with the reviewer's
    decision: {action:"confirm"|"replan", outcomes:{scope:[...]}, note, add, scopes}."""
    run_id = state["run_id"]
    pending = state.get("pending_outcomes", {}) or {}
    payload = {
        "gate": "outcomes",
        "workflow": state.get("workflow"),
        "outcomes": pending,
        "replan_round": int(state.get("replan_iteration", 0) or 0),
        "max_replan": MAX_REPLAN_ROUNDS,
    }
    emit(run_id, "awaiting_human", payload)
    flush_events()   # persist the gate event before parking, so a server kill can't lose it
    decision = interrupt(payload) or {}
    return {"outcome_decisions": decision, "status": "running"}


def route_after_outcome_gate(state: Dict[str, Any]) -> str:
    """Loop back to re-plan when the reviewer asked for it (bounded by MAX_REPLAN_ROUNDS); else apply
    the confirmed outcomes and continue to generation."""
    d = state.get("outcome_decisions") or {}
    if d.get("action") == "replan" and int(state.get("replan_iteration", 0) or 0) < MAX_REPLAN_ROUNDS:
        return "replan_outcomes"
    return "apply_outcomes"


def apply_outcomes(state: Dict[str, Any]) -> Dict[str, Any]:
    """Write the reviewer's confirmed/edited outcomes into `set_plan[scope].outcomes` so the
    generation nodes read them. No edits → keep the planned outcomes already in set_plan."""
    run_id = state["run_id"]
    d = state.get("outcome_decisions") or {}
    confirmed: Dict[str, List[str]] = d.get("outcomes") or {}
    sp = state.get("set_plan", {}) or {}
    updates: Dict[str, Any] = {}
    for scope, outs in confirmed.items():
        cleaned = [o.strip() for o in (outs or []) if str(o).strip()]
        if not cleaned:
            continue
        entry = dict(sp.get(scope, {}))
        entry["outcomes"] = cleaned
        updates[scope] = entry
        # Re-emit `plan` with the CONFIRMED outcomes so the UI's outcome chips reflect the reviewer's
        # edits (the earlier plan event carried the pre-edit outcomes). Frontend updates set.outcomes.
        emit(run_id, "plan", {"set": scope, "outcomes": cleaned, "count": len(cleaned)})
    return {"set_plan": updates} if updates else {}


def replan_outcomes(state: Dict[str, Any]) -> Dict[str, Any]:
    """Re-plan the requested scope(s) with the reviewer's note / "add N more", then loop back to the
    gate. Generic: each scope's grounding text comes from `set_plan[scope].text`."""
    run_id = state["run_id"]
    d = state.get("outcome_decisions") or {}
    note = (d.get("note") or "").strip() or "Revise the outcomes — improve coverage and quality."
    add = int(d.get("add") or 0)
    target = int(state.get("target_outcome_count") or 0)
    pending = dict(state.get("pending_outcomes", {}) or {})
    sp = state.get("set_plan", {}) or {}
    scopes = d.get("scopes") or list(pending.keys())

    new_pending: Dict[str, List[str]] = {}
    for scope in scopes:
        check_stop(run_id)
        current = pending.get(scope, []) or []
        content = (sp.get(scope, {}) or {}).get("text", "")
        want = (len(current) + add) if add > 0 else (target if target > 0 else 0)
        if want > 0:
            directive = (f"Produce **exactly {want}** outcomes "
                         f"({'add about ' + str(add) + ' more than the current list' if add > 0 else 'the reviewer-set count'}).")
        else:
            directive = "Choose a sensible number that genuinely covers the content; do not pad."
        prompt = fill(
            load_prompt("23_replan_outcomes"),
            note=note,
            count_directive=directive,
            current_outcomes="\n".join(f"- {o}" for o in current) or "(none)",
            content=content,
        )
        try:
            res = traced(run_id, "replan", "23_replan_outcomes", prompt,
                         lambda p, cfg: get_critic_llm().with_structured_output(_PlanResult).invoke(p, config=cfg))
            outs = [o.strip() for o in res.outcomes if o.strip()]
        except Exception as exc:  # keep the current list on failure — never strand the reviewer
            emit(run_id, "replan", {"scope": scope, "warn": f"replan failed: {exc}"}, level="warn")
            outs = list(current)
        if want > 0:
            outs = fit_count(outs, want)
        new_pending[scope] = outs or list(current)

    merged = {**pending, **new_pending}
    round_no = int(state.get("replan_iteration", 0) or 0) + 1
    emit(run_id, "replan", {"round": round_no, "outcomes": merged})
    return {"pending_outcomes": merged, "replan_iteration": round_no}
