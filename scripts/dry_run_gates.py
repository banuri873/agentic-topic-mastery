"""No-API dry run of the new gate wiring (Features C + F.2 + D).

Runs the REAL graph + node code, but mocks every external call (OpenRouter LLM, Postgres store,
provenance, events) and swaps the Postgres checkpointer for an in-memory one. Proves the new
topology executes and the gates fire in order — without spending a cent or touching the DB.

    PYTHONPATH=. .venv/bin/python scripts/dry_run_gates.py
"""
from __future__ import annotations

import sys

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

import backend.agent.graph as graph_mod
import backend.agent.module as module_mod
import backend.agent.nodes as nodes_mod
import backend.agent.outcome_review as oreview_mod
import backend.agent.practice as practice_mod
from backend.agent.nodes import _CheckResult, _LangResult, _PlanResult, _SplitResult

def _fake_emit(run_id, node, payload, level="info"):
    pass   # SSE events are irrelevant to the structural dry run


def _fake_traced(run_id, label, prompt_name, prompt, fn):
    return fn(prompt, {})


class _FakeStructured:
    def __init__(self, schema):
        self.schema = schema

    def invoke(self, prompt, config=None):
        s = self.schema
        if s is _PlanResult:
            return _PlanResult(outcomes=["alpha_concept", "beta_concept", "gamma_concept", "delta_idea"])
        if s is _SplitResult:
            return _SplitResult(seam_index=1)
        if s is _CheckResult:
            return _CheckResult(checks=[], confidence=1.0)
        if s is _LangResult:
            return _LangResult(is_coding=False, primary_language="")
        return s()


class _FakeCritic:
    def with_structured_output(self, schema):
        return _FakeStructured(schema)


class _Chunk:
    content = ""   # no parseable -END- block → 0 questions, but the flow still runs


class _FakeLLM:
    def stream(self, prompt, config=None):
        yield _Chunk()

    def invoke(self, prompt, config=None):
        return _Chunk()


_CANNED_SRC = {
    "text": "# Topic A\nAlpha body text.\n\n# Topic B\nBeta body text.\n\n# Topic C\nGamma body text.\n",
    "outcomes": ["seed_outcome"],
    "session_title": "Dry Run Session",
    "module": "",
}


def _patch():
    """Swap external calls on every agent module that uses them (functions resolve these as globals
    at call time, so setattr on the module works even after `from x import y`)."""
    for m in (nodes_mod, practice_mod, module_mod, oreview_mod):
        for name, fake in (
            ("emit", _fake_emit),
            ("traced", _fake_traced),
            ("get_llm", lambda: _FakeLLM()),
            ("get_critic_llm", lambda: _FakeCritic()),
            ("rules_block", lambda *a, **k: ""),
            ("record_prompt", lambda *a, **k: 0),
            ("record_result", lambda *a, **k: None),
            ("make_usage_cb", lambda *a, **k: None),
            ("app_store", lambda: object()),
            ("get_source", lambda store, course, session: dict(_CANNED_SRC)),
        ):
            if hasattr(m, name):
                setattr(m, name, fake)
    # In-memory checkpointer instead of Postgres.
    graph_mod._GRAPH = None
    graph_mod._SAVER = InMemorySaver()


def _interrupt_payload(graph, cfg):
    snap = graph.get_state(cfg)
    for task in snap.tasks or []:
        for intr in getattr(task, "interrupts", []) or []:
            return intr.value
    return None


def _drive_to_gate(graph, cfg, inp):
    for _ in graph.stream(inp, cfg, stream_mode="updates"):
        pass
    return _interrupt_payload(graph, cfg)


def _run(name, payload, *, expect_first_gate):
    cfg = {"configurable": {"thread_id": payload["run_id"]}}
    graph = graph_mod.build_graph()
    p = _drive_to_gate(graph, cfg, payload)
    gate = (p or {}).get("gate")
    assert gate == expect_first_gate, f"{name}: first gate {gate!r} != {expect_first_gate!r}"
    print(f"  [{name}] first gate = {gate!r}  (outcomes scopes: {list((p or {}).get('outcomes', {}).keys()) or 'n/a'})")
    return graph, cfg, p


def main() -> int:
    _patch()
    print("Dry run — no OpenRouter, no Postgres (in-memory checkpointer, mocked LLM):\n")

    # 1) Classroom, auto split → first gate is the OUTCOME gate (split skipped).
    g, cfg, p = _run("classroom/auto", {
        "run_id": "dry_cls", "course": "c", "session": "s", "workflow": "classroom_quiz",
        "status": "running", "target_outcome_count": 0, "custom_split": False}, expect_first_gate="outcomes")
    assert set(p["outcomes"]) == {"set_a", "set_b"}, p["outcomes"]
    # confirm → should advance to the generation gate
    for _ in g.stream(Command(resume={"action": "confirm", "outcomes": {}}), cfg, stream_mode="updates"):
        pass
    p2 = _interrupt_payload(g, cfg)
    assert (p2 or {}).get("gate") == "generation", f"after confirm: {p2}"
    print("  [classroom/auto] confirm → generation gate ✓")

    # 2) Classroom, re-plan loop → confirm.
    g, cfg, p = _run("classroom/replan", {
        "run_id": "dry_replan", "course": "c", "session": "s", "workflow": "classroom_quiz",
        "status": "running", "target_outcome_count": 0, "custom_split": False}, expect_first_gate="outcomes")
    for _ in g.stream(Command(resume={"action": "replan", "note": "more", "add": 5, "scopes": ["set_a"]}),
                      cfg, stream_mode="updates"):
        pass
    p2 = _interrupt_payload(g, cfg)
    assert (p2 or {}).get("gate") == "outcomes" and p2.get("replan_round") == 1, f"replan loop: {p2}"
    print(f"  [classroom/replan] re-plan looped back to outcome gate (round {p2['replan_round']}) ✓")

    # 3) Classroom, custom split → first gate is the SPLIT gate.
    g, cfg, p = _run("classroom/custom_split", {
        "run_id": "dry_split", "course": "c", "session": "s", "workflow": "classroom_quiz",
        "status": "running", "target_outcome_count": 10, "custom_split": True}, expect_first_gate="split")
    assert "sections" in p and p["set_a"] and p["set_b"], p
    # confirm an edited split → should advance to the outcome gate
    for _ in g.stream(Command(resume={"set_a": [0], "set_b": [1, 2]}), cfg, stream_mode="updates"):
        pass
    p2 = _interrupt_payload(g, cfg)
    assert (p2 or {}).get("gate") == "outcomes", f"after split confirm: {p2}"
    print("  [classroom/custom_split] split gate → outcome gate ✓")

    # 4) Practice, target count → outcome gate (scope 'pool'), confirm → practice generation gate.
    g, cfg, p = _run("practice", {
        "run_id": "dry_prac", "course": "c", "session": "s", "workflow": "mcq_practice",
        "status": "running", "target_outcome_count": 5, "custom_split": False}, expect_first_gate="outcomes")
    assert list(p["outcomes"].keys()) == ["pool"], p["outcomes"]
    for _ in g.stream(Command(resume={"action": "confirm", "outcomes": {}}), cfg, stream_mode="updates"):
        pass
    p2 = _interrupt_payload(g, cfg)
    assert (p2 or {}).get("gate") == "generation", f"practice after confirm: {p2}"
    print("  [practice] confirm → generation gate ✓")

    print("\nALL DRY-RUN SCENARIOS PASSED ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())
