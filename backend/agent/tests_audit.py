"""Network-free self-tests for the content-audit workflow (Feature 12, accuracy-first phase).

Run: `.venv/bin/python -m backend.agent.tests_audit`  (no pytest / no DB / no network).

Covers the deterministic risk: the cross-run cache (upsert, human-verified pin, verdict-dependent
staleness), the "reuse fresh cache → zero web calls on a 2nd run" guarantee, the correctness judgment
assembly, the in-run gate⟲refine routing, and refine's correction + re-judge. LLM/web/DB are stubbed
with a tiny in-memory fake store, so this is fast and offline.
"""
from __future__ import annotations

import types
from datetime import datetime, timedelta, timezone

from backend import memory
from backend.agent import audit


def _ok(name): print(f"  ✓ {name}")


class FakeStore:
    """Minimal PostgresStore stand-in: get/put/search over an in-memory dict, namespace-exact."""
    def __init__(self): self.d = {}
    def get(self, ns, key):
        return self.d.get((tuple(ns), key))
    def put(self, ns, key, value, index=None):
        self.d[(tuple(ns), key)] = types.SimpleNamespace(
            namespace=tuple(ns), key=key, value=dict(value), score=None)
    def search(self, ns, query=None, limit=1000):
        return [it for (n, _k), it in self.d.items() if n == tuple(ns)]


def _iso_days_ago(days): return (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()


def test_cache_upsert_and_human_pin():
    s = FakeStore()
    assert memory.put_audit_entity(s, "text-davinci-003", verdict="deprecated", reason="retired",
                                   source_urls=["https://openai.com/x"], run_id="r1") is True
    got = memory.get_audit_entity(s, "text-davinci-003")
    assert got["verdict"] == "deprecated" and got["run_ids"] == ["r1"]
    # a re-check merges (not a new row) and appends run_ids
    assert memory.put_audit_entity(s, "text-davinci-003", verdict="deprecated", run_id="r2") is False
    assert memory.get_audit_entity(s, "text-davinci-003")["run_ids"] == ["r1", "r2"]
    # human-verified pin: a later AUTOMATED write must not overwrite a human verdict
    memory.put_audit_entity(s, "gpt-x", verdict="current", human_verified=True, run_id="r1")
    memory.put_audit_entity(s, "gpt-x", verdict="deprecated", run_id="r3")   # automated, should not win
    assert memory.get_audit_entity(s, "gpt-x")["verdict"] == "current"
    _ok("entity cache: upsert-merge + human-verified pin")


def test_verdict_dependent_staleness():
    # current fact goes stale at 31d; deprecated stays fresh; human_verified fresh for a long time.
    assert audit._entity_fresh({"verdict": "current", "last_checked": _iso_days_ago(10)}) is True
    assert audit._entity_fresh({"verdict": "current", "last_checked": _iso_days_ago(31)}) is False
    assert audit._entity_fresh({"verdict": "deprecated", "last_checked": _iso_days_ago(31)}) is True
    assert audit._entity_fresh({"verdict": "uncertain", "last_checked": _iso_days_ago(6)}) is False
    assert audit._entity_fresh({"verdict": "current", "human_verified": True,
                                "last_checked": _iso_days_ago(100)}) is True
    _ok("verdict-dependent TTL: current 30d / deprecated 90d / uncertain 5d / human 180d")


def test_verify_reuses_cache_zero_web(monkeypatch_app_store, calls):
    s = monkeypatch_app_store
    # Pre-seed a FRESH cached fact for one entity; leave another entity uncached.
    memory.put_audit_entity(s, "gpt-3.5-turbo", verdict="current", reason="active", run_id="old")
    state = {
        "run_id": "r", "course": "c", "session": "sess",
        "audit_artifacts": [
            {"item_id": "q0", "kind": "question", "artifact": "mcq", "title": "q0", "before": "use gpt-3.5-turbo"},
            {"item_id": "q1", "kind": "question", "artifact": "mcq", "title": "q1", "before": "use brand-new-model"},
        ],
        "audit_claims": [
            {"item_id": "q0", "entities": ["gpt-3.5-turbo"], "risk": "high"},
            {"item_id": "q1", "entities": ["brand-new-model"], "risk": "high"},
        ],
    }
    out = audit.verify_sources(state)
    facts = out["audit_entities"]
    assert "gpt-3.5-turbo" in facts and "brand-new-model" in facts
    # the fresh cached entity was reused (no investigate); only the new one was investigated
    assert calls["gpt-3.5-turbo"] == 0 and calls["brand-new-model"] == 1
    _ok("verify_sources: fresh cache reused (0 web), only NEW entity investigated")


def test_judge_and_route_and_summary():
    items = [
        {"item_id": "q0", "kind": "question", "artifact": "mcq", "title": "q0", "before": "..."},
        {"item_id": "q1", "kind": "question", "artifact": "mcq", "title": "q1", "before": "..."},
        {"item_id": "q2", "kind": "reading_section", "artifact": "reading", "title": "s0", "before": "..."},
    ]
    claims = {"q0": {"entities": ["m"], "risk": "high"}, "q1": {"entities": ["m"], "risk": "high"},
              "q2": {"entities": [], "risk": "none"}}
    facts = {"m": {"verdict": "deprecated", "reason": "retired", "source_urls": ["u"]}}
    judged = {"q0": {"status": "incorrect", "reason": "uses retired m", "entities": ["m"]},
              "q1": {"status": "correct", "reason": "", "entities": ["m"]}}
    findings = audit._build_findings(items, claims, facts, judged)
    by = {f["qid"]: f for f in findings}
    assert by["q0"]["status"] == "incorrect" and by["q1"]["status"] == "correct"
    assert by["q2"]["status"] == "correct"                  # non-flagged default
    assert by["q0"]["source_urls"] == ["u"]                 # entity sources surfaced
    s = audit._summarize(findings, {"q0": {"agree": True}, "q1": {"agree": False}})
    assert s["total"] == 3 and s["incorrect"] == 1 and s["correct"] == 2
    assert s["graded"] == 2 and s["agreed"] == 1 and s["accuracy"] == 0.5
    # routing: disagreement + action refine → refine; all-agree or finish → finalize
    assert audit.route_after_audit_gate({"audit_action": "refine", "audit_refine_round": 0,
                                          "audit_grades": {"q0": {"agree": False}}}) == "refine_judgments"
    assert audit.route_after_audit_gate({"audit_action": "finish",
                                         "audit_grades": {"q0": {"agree": False}}}) == "finalize_audit"
    assert audit.route_after_audit_gate({"audit_action": "refine",
                                         "audit_grades": {"q0": {"agree": True}}}) == "finalize_audit"
    _ok("judge assembly + accuracy summary + gate routing (refine vs finish)")


def test_refine_corrects_and_relearns(monkeypatch_app_store, stub_llm):
    s = monkeypatch_app_store
    # agent said the item is incorrect (entity 'm' deprecated); reviewer disagrees → it's actually correct.
    memory.put_audit_entity(s, "m", verdict="deprecated", reason="thought retired", run_id="r")
    state = {
        "run_id": "r", "course": "c", "session": "sess",
        "audit_artifacts": [{"item_id": "q0", "kind": "question", "artifact": "mcq", "title": "q0", "before": "uses m"}],
        "audit_claims": [{"item_id": "q0", "entities": ["m"], "risk": "high"}],
        "audit_findings": [{"qid": "q0", "item_id": "q0", "kind": "question", "artifact": "mcq", "title": "q0",
                            "before": "uses m", "status": "incorrect", "reason": "uses retired m",
                            "entities": [{"entity": "m", "verdict": "deprecated", "reason": "", "sources": []}],
                            "source_urls": [], "consulted": []}],
        "audit_entities": {"m": {"entity": "m", "verdict": "deprecated"}},
        "audit_grades": {"q0": {"agree": False, "corrected_status": "correct", "reason": "m is still on the active list"}},
        "audit_refine_round": 0,
    }
    out = audit.refine_judgments(state)
    # entity fact was corrected to current + human_verified
    fact = memory.get_audit_entity(s, "m")
    assert fact["verdict"] == "current" and fact["human_verified"] is True
    # a lesson was distilled + persisted
    assert len(memory.get_audit_lessons(s)) >= 1
    # the disagreed item was re-judged to the stubbed verdict (correct) and round advanced
    assert out["audit_refine_round"] == 1
    assert {f["qid"]: f["status"] for f in out["audit_findings"]}["q0"] == "correct"
    _ok("refine_judgments: human-verify fact + distil lesson + in-run re-judge")


def main():
    print("content-audit self-tests (accuracy-first phase)")
    test_cache_upsert_and_human_pin()
    test_verdict_dependent_staleness()
    test_judge_and_route_and_summary()

    # verify_sources reuse: fake store + counted investigate stub
    s1 = FakeStore()
    calls = {}
    def _stub_investigate(entity, *, context="", force_refresh=False):
        calls[entity] = calls.get(entity, 0) + 1
        return {"entity": entity, "entity_type": "", "verdict": "deprecated", "reason": "x",
                "source_urls": ["u"], "evidence": "", "confidence": 0.9, "consulted": []}
    audit.app_store = lambda: s1
    audit.investigate = _stub_investigate
    calls.setdefault("gpt-3.5-turbo", 0); calls.setdefault("brand-new-model", 0)
    test_verify_reuses_cache_zero_web(s1, calls)

    # refine: fake store + stubbed critic LLM (lesson distil returns one lesson; judge returns 'correct')
    s2 = FakeStore()
    audit.app_store = lambda: s2

    class _Res:
        def __init__(self, **k): self.__dict__.update(k)
    class _Structured:
        def __init__(self, schema): self.schema = schema
        def invoke(self, prompt):
            if getattr(self.schema, "__name__", "") == "_LessonList":
                return _Res(lessons=["Check the provider's active-models page before marking deprecated."])
            return _Res(items=[audit._ItemJudge(item_id="q0", status="correct", reason="ok", entities=["m"])])
    class _LLM:
        def with_structured_output(self, schema): return _Structured(schema)
    audit.get_critic_llm = lambda: _LLM()
    test_refine_corrects_and_relearns(s2, True)

    print("ALL AUDIT SELF-TESTS PASSED")


if __name__ == "__main__":
    main()
