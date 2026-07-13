# Audit — backend + frontend bug/robustness report (2026-07-10)

Scope: `agentic-mcq-generation-workflow/` backend + frontend. Issue classes: correctness,
robustness/error-handling, design/maintainability, performance/cost. **Deliverable: report only —
no code was changed.**

## How this was produced

Three parallel read-only agents swept the core LangGraph engine, the supporting backend
(API/SSE/cost/memory), and the React frontend, producing ~50 raw findings. **Every High/Critical
claim was then re-verified against the actual source.** The majority did not survive verification —
they misread deliberate design choices. The confirmed issues below are what remains after that
filter, plus the notable false positives (documented so you know they were checked).

**Headline:** the workflow is markedly more robust than the raw agent output suggested. There are
**no confirmed critical-correctness or race-condition bugs.** The real issues are Low–Medium
robustness/observability gaps and two design/maintainability items.

---

## Confirmed findings

| # | Sev | Class | Location | Issue |
|---|-----|-------|----------|-------|
| 1 | Medium | Correctness (edge) | `events.py:113`, `api/agent.py:125-136` | Multiple SSE subscribers to one run share a single `bus.q`; concurrent viewers steal each other's *live* events |
| 2 | Medium | Perf/robustness | `events.py:112,127` | `_BUSES` dict + per-run `history` list never evicted → memory grows for the process lifetime |
| 3 | Med | Design | `nodes.py:448-536` vs `practice.py:146-250` | ~70 lines of generate→parse→concept-check↔refine→eligibility duplicated between `process_set` and `generate_practice_pool` |
| 4 | Low-Med | Robustness/observability | `concurrency.py:40` | `pmap` swallows per-item exceptions to `None` with **no logging**; a failed optimize batch is invisible |
| 5 | Low-Med | Robustness (UX) | `api.js:103-114`, `Generate.jsx:145-194` | No `EventSource.onerror`; gate-submit handlers use `try/finally` with **no `catch`** → a failed resume/stream error surfaces nothing to the reviewer |
| 6 | Low | Robustness | `content.py:70-73`, `app.py` | No `MAX_CONTENT_LENGTH`; upload reads the whole file into memory (`.read()`) |
| 7 | Low | Robustness | `nodes.py:481`, `practice.py:181` | Trailing generation buffer with no closing `-END-` is silently dropped → last question lost if the model omits the final marker |
| 8 | Low | Robustness | `api/agent.py:158` | resume `qid` validation (`not d["qid"]`) accepts a whitespace-only qid (`" "`) |
| 9 | Low | Robustness | `api/agent.py:119,135` | SSE `_gen()`'s `json.dumps` is unguarded; a non-serializable payload would crash the generator (latent — payloads are normally serializable) |
| 10 | Low | Design | `nodes.py` (699 lines) | Mixes code-detection, section-splitting, planning, generation, and gates in one module |

---

## Detail + suggested fix

### 1. Multi-subscriber SSE event stealing — Medium
`RunBus` has one `self.q` (`events.py:113`) and the stream endpoint drains it with `bus.q.get()`
(`api/agent.py:127`). If two browser tabs stream the **same live run**, each live event is delivered
to only one of them, and `close()` enqueues a single sentinel that only one consumer sees. History
replay on connect masks most of this, so in practice a second viewer sees a stale-then-frozen view.
**Fix:** give each subscriber its own queue — keep a `set` of subscriber queues on the bus, `push()`
fans out to all of them, `close()` sentinels each. (Single-tab usage is unaffected today.)

### 2. Unbounded bus/history retention — Medium
`get_bus` inserts into module-level `_BUSES` (`events.py:127`) and `close()` only flips
`self.closed` — the bus and its full `history` list are never removed. On a long-lived server this
grows without bound across runs. **Fix:** evict the bus from `_BUSES` a short grace period after
`close()` (durable history in `agent_step_events` already covers late reconnects via
`load_history`), and/or cap `history` length.

### 3. Duplicated generation body — Medium (design)
`process_set` (`nodes.py:448`) and `generate_practice_pool` (`practice.py:146`) are near-identical:
same streaming `-END-` parse loop, same concept-check↔refine loop, same eligibility flagging, same
`set_done`/`pool_done` emit shape. Divergence risk is high (a fix to one silently misses the other).
**Fix:** extract a shared `_generate_and_refine(...)` helper; the two nodes keep only their
prompt/label/type-stamping differences.

### 4. `pmap` silent failures — Low-Medium
`concurrency.py:40` catches every per-item exception and returns `None` with no log. The rubric
critic path handles `None` fail-safe (good), but `_run_optimize` returning `[]` because its whole
group raised inside `pmap` is completely invisible — a round of "fixes" silently does nothing.
**Fix:** `_log.warning` (or `emit(..., level="warn")`) the exception+item index before setting
`None`. Behaviour stays graceful; failures become diagnosable.

### 5. Frontend has no error surface for stream/gate failures — Low-Medium
`streamRun` (`api.js:103`) sets `onopen`/`onmessage` but no `onerror`, so a dropped SSE connection
silently auto-reconnects (self-healing, but a persistently-down backend looks like a live-but-idle
run). And `submitReview`/`submitOutcomes`/`replanOutcomes`/`submitSplit` (`Generate.jsx:145-194`)
wrap `await resume(...)` in `try/finally` with **no `catch`** — a 5xx on resume re-enables the button
but shows nothing (the page already has a `setError` channel used by the start handlers). **Fix:** add
`catch (e) { setError(e); }` to the gate-submit handlers, and an `onerror` on the EventSource that
flips a "connection lost" state after N failed reconnects.

### 6. Unbounded upload — Low
`content.py:73` does `upload_file.read().decode(...)` with no size check and `app.py` sets no
`MAX_CONTENT_LENGTH`. A large upload can OOM the single Flask process. Low risk (internal, no auth)
but trivial to harden. **Fix:** set `app.config["MAX_CONTENT_LENGTH"]` and/or check
`request.content_length` before reading.

### 7. Dropped trailing question block — Low
The stream loop (`nodes.py:481`, `practice.py:181`) only parses blocks *before* a `-END-`; whatever
remains in `buffer` after the last `-END-` is discarded. If the model ends its final question
without the closing marker, that question is silently lost. **Fix:** after the stream, attempt to
parse a non-empty residual `buffer` as a final block (guarded by `structural_ok`).

### 8. Whitespace qid accepted — Low
`api/agent.py:158`: `not d["qid"]` rejects `""` but a `" "` qid passes and then fails to match any
question at resume. **Fix:** `not d["qid"].strip()`.

### 9. Unguarded SSE serialization — Low (latent)
`api/agent.py:119/135` call `json.dumps` inside the generator with no try/except; a non-serializable
payload crashes the generator (client reconnects and re-replays in a loop). Payloads are normally
serializable (they're also `json.dumps`'d by the durable writer), so this is latent. **Fix:** wrap
per-event dumps and skip/annotate on failure.

### 10. `nodes.py` breadth — Low (design)
699 lines spanning code-detection (`_detect_code`/`_looks_like_code`), section splitting, planning,
generation, and gates. **Fix (optional):** move detection + splitting into their own module to keep
each file focused.

---

## Notable FALSE POSITIVES (checked and dismissed)

These were reported as High/Critical by the sweep but are **not bugs** — the code is correct by
design. Listed so the design intent is on record.

- **`merge_dict` "non-commutative / lost set data"** — parallel `process_set` branches write
  **disjoint keys** (`set_plan["set_a"]` vs `["set_b"]`, qid-keyed `outcome_checks`), so
  `{**cur, **upd}` is order-independent as used. `iteration` uses a max-merge reducer. Correct.
- **Eligibility-flag mutation "race"** (`nodes.py:515`) — `questions` is a node-local list of
  freshly-parsed `Question` objects, disjoint per branch, never shared across threads.
- **Shallow-copy "race"** in `plan_sets`/`process_set` — `plan_sets` is explicitly *outside* the
  `Send` fan-out (runs once, sequentially) and `entry["outcomes"] = …` reassigns a key on a fresh
  `dict(...)`, not an in-place mutation of shared state.
- **`_refine` "falls back to stale original"** — matching by `question_key` is deliberate (refined
  blocks get new qids), and `by_key` holds the refined version where one exists.
- **Rubric optimize "reads stale scores"** — `rubric.py:428-429` re-scores changed questions before
  the loop re-derives `failing`.
- **`_enforce_count` `id()` "fragility"** — `id()` is used on the same in-memory list within a single
  call; references are identical, never reloaded.
- **Optionless code types "unvalidated"** — `structural_ok` validates `CODE_ANALYSIS_TEXTUAL`/
  `FIB_CODING` (CODE + OUTPUT) and runs right after parse.
- **`usd_to_inr_rate` / `cost_inr` TypeError** — both are inside `try/except`; `cost_inr` only
  multiplies inside `if rc.get("usd") is not None`.
- **"LLM call hangs forever"** — `get_llm`/`get_critic_llm` set `timeout=60` (× `max_retries=2`), so a
  single call can't hang indefinitely.
- **`useAgentRun` "missing `openStream` dep → SSE thrashing"** — the effect deps are
  `[runId, openStream]` and `openStream` is a `useCallback(…, [])`, i.e. stable; no thrash.
- **"Dangling EventSource on resume"** — `resume` reopens only when the ref is closed
  (`readyState === 2`); the effect cleanup closes the prior stream on `runId` change.
- **`apply_outcomes` empty-return "loses edits"** — returning `{}` on no-edit correctly keeps the
  planned outcomes already in `set_plan`; confirm sends the full outcome set.
- **Batch-writer "data loss"** (`events.py:70-73`) — best-effort telemetry, failure is logged; a
  dropped `agent_step_events` row never affects run correctness. By design.

---

## Suggested priority order

1. **#4 + #5** (observability): cheap, high value — make silent pmap/resume/stream failures visible.
2. **#1 + #2** (SSE lifecycle): per-subscriber queues + bus eviction; matters as usage/uptime grows.
3. **#3** (dedupe generation body): reduces future-bug surface.
4. **#6–#10**: quick hardening/cleanup as convenient.
