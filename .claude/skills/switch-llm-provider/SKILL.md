---
name: switch-llm-provider
description: >-
  Switch the agentic app's LLM provider between OpenRouter (default) and an OpenAI-compatible proxy
  (LiteLLM/Azure at http://43.204.71.128:4000, model gpt-4o) — a fallback for when OpenRouter credits
  run out. Use when the user says "switch the LLM provider", "use the proxy / azure / gpt-4o model",
  "openrouter credits are out / exhausted", "fall back the model / provider", or "switch back to
  openrouter". Additive + reversible: it never removes the OpenRouter config, just flips a flag.
---

# Switch the agentic app's LLM provider (OpenRouter ↔ OpenAI-compatible proxy)

Route `backend/agent/llm.py`'s `get_llm()` / `get_critic_llm()` at either **OpenRouter** (default) or an
**OpenAI-compatible proxy** (`http://43.204.71.128:4000`, `gpt-4o`; mirrored in `utils/llm_provider.py`).
Both are OpenAI-compatible, so the switch is just base_url + api_key + model — the return type stays
`ChatOpenAI`, so `.invoke` / `.stream` / `.with_structured_output` keep working with **no call-site
changes**. The proxy is the fallback when OpenRouter credits are exhausted.

**Golden rule: additive + reversible.** Never remove or repurpose the existing `openrouter_*` /
`critic_model` / `embedding_*` settings or `.env` lines. Only add the proxy fields + the `LLM_PROVIDER`
flag, and flip that flag. Default stays `openrouter`.

## Argument
Target provider: `proxy` or `openrouter`. If the user didn't say, infer from the request
("credits out / use the proxy / gpt-4o" → `proxy`; "switch back / restore openrouter" → `openrouter`)
and confirm.

## Procedure

### 1. Ensure the code support exists (idempotent — add only what's missing; never edit the OpenRouter path)
Working dir: `agentic-mcq-generation-workflow/`.

**`backend/settings.py`** — add these fields to `Settings` if not already present (keep every existing
field untouched):
```python
llm_provider: str = "openrouter"                       # "openrouter" | "proxy"   (env LLM_PROVIDER)
openai_api_base: str = "http://43.204.71.128:4000"     # env OPENAI_API_BASE
openai_api_key: str = ""                               # env OPENAI_API_KEY
openai_model: str = "gpt-4o"                           # env OPENAI_MODEL
```
(Env-var names match `utils/llm_provider.py` so one `.env` config drives both.)

**`backend/agent/llm.py`** — add a selector and use it in both builders (keep `@lru_cache`, keep
returning `ChatOpenAI`; do NOT change the OpenRouter branch):
```python
def _provider():
    """(base_url, api_key, gen_model, critic_model) for the active provider (settings.llm_provider)."""
    if settings.llm_provider == "proxy":
        m = settings.openai_model
        return settings.openai_api_base, settings.openai_api_key, m, m   # gpt-4o for gen + critic
    return (settings.openrouter_base_url, settings.openrouter_api_key,
            settings.openrouter_model, settings.critic_model or settings.openrouter_model)
```
- `get_llm(temperature=…)` → build `ChatOpenAI(model=gen_model, base_url=base, api_key=key, …)` from `_provider()`.
- `get_critic_llm()` → same but `model=critic_model`, `temperature=0.0`.

**`backend/agent/cost.py`** — in `key_usage()`, early-return `None` when
`settings.llm_provider != "openrouter"` (OpenRouter's `/auth/key` exact-cost diff is meaningless under
the proxy, so cost degrades to the token estimate instead of a misleading unchanged-balance ₹0).

### 2. Flip the `.env` (append/update only — leave `OPENROUTER_*` / `CRITIC_MODEL` lines in place)
- **proxy:**
  ```
  LLM_PROVIDER=proxy
  OPENAI_API_BASE=http://43.204.71.128:4000
  OPENAI_API_KEY=<the proxy key>
  OPENAI_MODEL=gpt-4o
  ```
- **openrouter:** set `LLM_PROVIDER=openrouter` (the `OPENAI_*` lines can stay; they're ignored).
- Mirror the four keys (placeholders) into `.env.example`.

### 3. Verify (don't declare done until these pass)
- `PYTHONPATH=. .venv/bin/python -c "from backend.settings import settings as s; print(s.llm_provider)"`
  → prints the target.
- `PYTHONPATH=. .venv/bin/python scripts/dry_run_gates.py` → still green (mocked LLM; proves imports/graph OK).
- **Live provider check** (real call to the *selected* provider — small spend on that provider, not
  necessarily OpenRouter):
  ```python
  from backend.agent.llm import get_llm, get_critic_llm
  from pydantic import BaseModel
  class T(BaseModel): ok: bool
  print(get_llm().invoke("Reply with the word OK").content)             # plain call
  print(get_critic_llm().with_structured_output(T).invoke("Return ok=true"))  # structured/function-calling
  ```
  Both must succeed — the structured call is the make-or-break test that the proxy's `gpt-4o` supports
  OpenAI function-calling / json-schema (the critic depends on it).
- **Restart the API** (`uvicorn backend.api.main:app --port 5001`) so the new provider loads — `get_llm`/
  `get_critic_llm` are `@lru_cache`d and settings load at boot; a running server won't pick it up otherwise.

## Notes / gotchas
- Embeddings (`text-embedding-3-small` via `embedding_*` → OpenRouter) are ingestion-only, not part of
  a generation run — this skill does NOT switch them. If ingestion is needed while OpenRouter is dry,
  point `EMBEDDING_*` at a proxy that serves embeddings (separate change).
- Exact per-run ₹/$ cost (OpenRouter usage diff) is unavailable under the proxy → the run report shows
  the token-price estimate instead. Optionally update `price_input_per_m`/`price_output_per_m` to
  gpt-4o pricing for a truer estimate.
- If the proxy rejects `.with_structured_output`, the whole critic/plan/split path breaks — that's why
  the live structured check is mandatory before relying on the proxy.
