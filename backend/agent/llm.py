"""The agent LLM — Claude Haiku 4.5 via OpenRouter's OpenAI-compatible chat endpoint.

One place to build the chat model. `get_llm()` returns a plain text model; `structured(Schema)`
returns a model that emits a validated pydantic object (used by split/plan/concept-check/feedback).
Generation + refine use the plain model (they emit MD `-END-` blocks parsed by `mcq_parser`).
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from langchain_openai import ChatOpenAI

from backend.settings import settings

_PROMPTS = Path(__file__).resolve().parent / "prompts"


def _provider() -> tuple[str, str, str, str]:
    """(base_url, api_key, gen_model, critic_model) for the active provider (settings.llm_provider).

    "proxy" → the OpenAI-compatible LiteLLM/Azure proxy (gpt-4o for both gen + critic), the fallback
    when OpenRouter credits are exhausted. Default "openrouter" is unchanged. Both are OpenAI-compatible,
    so the returned ChatOpenAI keeps working with .invoke/.stream/.with_structured_output unchanged.
    """
    if settings.llm_provider == "proxy":
        m = settings.openai_model
        return settings.openai_api_base, settings.openai_api_key, m, m
    return (settings.openrouter_base_url, settings.openrouter_api_key,
            settings.openrouter_model, settings.critic_model or settings.openrouter_model)


def _proxy_metadata(step: str) -> dict | None:
    """The LiteLLM/Azure proxy REQUIRES a metadata block (project_name/team/meta/feature/step) on every
    request — sent via ChatOpenAI(extra_body=…). Mirrors utils/llm_provider.py. None on OpenRouter."""
    if settings.llm_provider != "proxy":
        return None
    return {"metadata": {
        "project_name": "gen-ai-courseware",
        "team": "nxtwave",
        "meta": {},
        "feature": "mcq-generation",
        "step": step,
    }}


@lru_cache(maxsize=1)
def get_llm(temperature: float = 0.4) -> ChatOpenAI:
    """Chat model for generation. Slightly creative; deterministic enough to follow format."""
    base, key, gen_model, _critic = _provider()
    return ChatOpenAI(
        model=gen_model,
        base_url=base,
        api_key=key,
        temperature=temperature,
        max_tokens=settings.llm_max_tokens,   # cap output → fits the balance, avoids 64k-default 402s
        max_retries=2,      # absorb transient 429s when calls run concurrently (Feature 5.1)
        timeout=60,
        extra_body=_proxy_metadata("generate"),   # required by the proxy; None on OpenRouter
    )


@lru_cache(maxsize=1)
def get_critic_llm() -> ChatOpenAI:
    """Low-temperature model for checking/planning/splitting — stable verdicts.

    Uses `settings.critic_model` (a STRONGER model than generation) so the rubric critic catches the
    subtle quality checkpoints a small model skips — giveaway option length (2.1/3.2), recall-only
    questions (5.1), weak distractors (2.5/5.3). Falls back to `openrouter_model` when unset."""
    base, key, _gen, critic_model = _provider()
    return ChatOpenAI(
        model=critic_model,
        base_url=base,
        api_key=key,
        temperature=0.0,
        max_tokens=settings.llm_max_tokens,   # cap output → fits the balance, avoids 64k-default 402s
        max_retries=2,      # absorb transient 429s when calls run concurrently (Feature 5.1)
        timeout=60,
        extra_body=_proxy_metadata("critic"),   # required by the proxy; None on OpenRouter
    )


@lru_cache(maxsize=1)
def get_audit_llm() -> ChatOpenAI:
    """Low-temperature model for the content-audit investigator agent (Feature 12).

    Uses the GENERATION model (Sonnet, cheaper than the Opus critic) at temperature 0 because the
    investigator runs a multi-step tool-using loop (search_docs / fetch_doc) per flagged item — the
    Opus critic would be needlessly expensive across `audit_max_verify_items × audit_verify_max_steps`
    calls. Callers `.bind_tools([...])` on this to enable tool-calling (the one place in the app that
    does). Deterministic verdicts (temp 0) matter for a currency judgment."""
    base, key, gen_model, _critic = _provider()
    return ChatOpenAI(
        model=gen_model,
        base_url=base,
        api_key=key,
        temperature=0.0,
        max_tokens=settings.llm_max_tokens,
        max_retries=2,
        timeout=60,
        extra_body=_proxy_metadata("audit"),
    )


def load_prompt(name: str) -> str:
    """Read a prompt template from backend/agent/prompts/ (e.g. '01_split_session')."""
    return (_PROMPTS / f"{name}.md").read_text(encoding="utf-8")


def fill(template: str, **values: str) -> str:
    """Replace every {{placeholder}} with its value; raise if the TEMPLATE has any unbound.

    Validation runs against the template's OWN placeholders only — substituted values are data,
    not template, and must not be re-scanned. A session's content can legitimately contain
    `{{...}}` (e.g. prompt-engineering reading material with `{{CONCEPT}}`, `{{JOB_ROLE}}`); if we
    checked the rendered output we'd misread that injected text as unbound placeholders and crash.
    """
    import re
    declared = set(re.findall(r"\{\{(\w+)\}\}", template))
    missing = sorted(declared - set(values))
    if missing:
        raise ValueError(f"Unbound prompt placeholders: {missing}")
    out = template
    for key, val in values.items():
        out = out.replace("{{" + key + "}}", str(val))
    return out
