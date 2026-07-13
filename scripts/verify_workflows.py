"""Headless end-to-end verification harness for the in-scope workflows.

Drives classroom_quiz / mcq_practice / module_quiz through the REAL graph via the same run-lifecycle
functions the API uses (`start_run` → poll → `resume_run([])` at each gate → repeat until terminal),
auto-accepting every gate with an empty decision list — the same "accept all" semantics as the
headless CLI. This exists because `backend.agent.run._cli` only wires classroom_quiz; this harness
covers practice + module too, with no browser, and doubles as the regression smoke test for the
FastAPI migration (it reuses run.py unchanged, so it validates the run layer under either framework).

mock_interview is intentionally OUT of scope (external harvest / rate limits).

Usage (from the workflow root, .venv active, PYTHONPATH=.):
    python scripts/verify_workflows.py classroom --course induction_session --session awareness_session
    python scripts/verify_workflows.py practice  --course introduction_to_generative_ai --session exploring_gen_ai_capabilities --target 5
    python scripts/verify_workflows.py module    --course introduction_to_generative_ai --sessions gen_ai_in_action,exploring_gen_ai_capabilities --name "GenAI Basics Module" --target 5

Exit code 0 == the run reached `done` and (for generation workflows) produced at least one export.
"""
from __future__ import annotations

import argparse
import sys
import time

WORKFLOW_ALIASES = {
    "classroom": "classroom_quiz",
    "classroom_quiz": "classroom_quiz",
    "practice": "mcq_practice",
    "mcq_practice": "mcq_practice",
    "module": "module_quiz",
    "module_quiz": "module_quiz",
}


def _wait_until_parked(run_id: str, is_live, timeout: float = 900.0) -> None:
    """Block until the driver thread detaches (parked at a gate or terminal)."""
    deadline = time.monotonic() + timeout
    while is_live(run_id):
        if time.monotonic() > deadline:
            raise TimeoutError(f"run {run_id} still live after {timeout}s")
        time.sleep(1.0)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workflow", choices=sorted(WORKFLOW_ALIASES))
    ap.add_argument("--course", required=True)
    ap.add_argument("--session", help="single session (classroom / practice)")
    ap.add_argument("--sessions", help="comma-separated session ids (module)")
    ap.add_argument("--name", default="Verification Module", help="module_name (module)")
    ap.add_argument("--target", type=int, default=0, help="target_outcome_count (0 = agent decides)")
    ap.add_argument("--max-gates", type=int, default=12, help="safety cap on gate resumes")
    args = ap.parse_args()

    workflow = WORKFLOW_ALIASES[args.workflow]

    # Import inside main so --help works without a DB connection.
    from backend.agent.run import get_result, is_live, resume_run, start_run
    from backend.agent.storage import ensure_schema
    from backend.ingestion.parse import slugify
    from backend.memory import app_store, ensure_rubric_checkpoints

    ensure_schema()
    ensure_rubric_checkpoints(app_store())  # parity with the CLI

    t0 = time.monotonic()
    if workflow == "module_quiz":
        sessions = [s.strip() for s in (args.sessions or "").split(",") if s.strip()]
        if not sessions:
            ap.error("module requires --sessions a,b,c")
        # Mirror the /run endpoint: the module identity/session is slugify(module_name).
        run_id = start_run(args.course, slugify(args.name), workflow, sessions=sessions,
                           module_name=args.name, target_outcome_count=args.target)
    else:
        if not args.session:
            ap.error(f"{args.workflow} requires --session")
        run_id = start_run(args.course, args.session, workflow, target_outcome_count=args.target)

    print(f"=== verify {workflow} :: run {run_id} ===", flush=True)

    gates = 0
    status = "running"
    while True:
        _wait_until_parked(run_id, is_live)
        res = get_result(run_id)
        status = res.get("status", "unknown")
        if status in ("done", "error"):
            break
        if status == "awaiting_human":
            gates += 1
            if gates > args.max_gates:
                print(f"!! exceeded --max-gates ({args.max_gates}); aborting", flush=True)
                break
            gate = (res.get("gate") or {}).get("gate", "?")
            print(f"  gate #{gates} [{gate}] → auto-accept (resume [])", flush=True)
            resume_run(run_id, [])   # empty decisions == accept all / confirm planned
            continue
        # stalled / unexpected non-terminal, non-parked state
        print(f"!! unexpected status={status}; stopping", flush=True)
        break

    elapsed = time.monotonic() - t0
    res = get_result(run_id)
    exported = res.get("exported", []) or []
    n_exported = sum(e.get("count", 0) for e in exported if isinstance(e, dict))
    print(f"\n--- result: status={res.get('status')} gates={gates} elapsed={elapsed:.1f}s ---", flush=True)
    print(f"  workflow={res.get('workflow')}  approved(rubric)={len(res.get('rubric_approved', []))}"
          f"  variants_approved={len(res.get('variants_approved', []))}"
          f"  practice={res.get('practice_summary', {})}", flush=True)
    for e in exported:
        if isinstance(e, dict) and e.get("zip"):
            print(f"  export: {e.get('set')}: {e.get('count')} → {e.get('zip')}", flush=True)
    if res.get("cost_estimate") is not None:
        print(f"  cost_estimate=${res.get('cost_estimate')}  (₹{res.get('cost_estimate_inr')})", flush=True)

    ok = res.get("status") == "done" and (workflow == "mock_interview" or n_exported > 0)
    print(f"\n{'PASS' if ok else 'FAIL'}: {workflow}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
