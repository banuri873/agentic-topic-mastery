"""Generic-feedback learning: distill failure reasons into reusable one-sentence rules, persist
them to the memory store, and load the top-k for prompt injection.

The store holds ONLY generic rule text (no questions, no session facts) — enforced by the distill
prompt and by us passing only *reasons* (never content) to the LLM.
"""
from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field

from backend.agent.llm import fill, get_critic_llm, load_prompt
from backend.memory import app_store, put_feedback_rule, relevant_feedback_rules


class _DistillResult(BaseModel):
    rules: List[str] = Field(default_factory=list)


def rules_block(k: int = 8, query: str = "") -> str:
    """Render generic rules for a prompt's {{feedback_rules}} slot.

    `query` (a problem/dimension description — e.g. concept-check failure reasons) enables semantic
    selection in semantic/hybrid mode. Blank query → frequency ranking (generation passes none: no
    concrete problem exists before any question is written).
    """
    rules = relevant_feedback_rules(app_store(), query, k=k)
    if not rules:
        return "(none yet)"
    return "\n".join(f"- {r}" for r in rules)


def distill_and_persist(not_met_reasons: List[str], human_reasons: List[str]) -> List[str]:
    """Turn this run's failure reasons into generic rules and store them. Returns the rules written."""
    if not not_met_reasons and not human_reasons:
        return []
    prompt = fill(
        load_prompt("06_feedback_distill"),
        not_met_reasons="\n".join(f"- {r}" for r in not_met_reasons) or "(none)",
        human_reasons="\n".join(f"- {r}" for r in human_reasons) or "(none)",
    )
    try:
        result = get_critic_llm().with_structured_output(_DistillResult).invoke(prompt)
    except Exception:
        return []
    store = app_store()
    written: List[str] = []
    for rule in result.rules:
        rule = (rule or "").strip()
        if rule:
            put_feedback_rule(store, rule, source="distill")
            written.append(rule)
    return written
