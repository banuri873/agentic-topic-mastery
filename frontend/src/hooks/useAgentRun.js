import { useEffect, useRef, useState, useCallback } from "react";
import { api } from "../lib/api.js";
import { derivePipeline } from "../lib/pipelineState.js";

// Pull the per-run cost out of a getRun() response (Feature 5.2). Available at ANY time (not just at
// done) — the exact OpenRouter usage diff (`cost_usd`), with a token-price estimate fallback. Returns
// null when neither is present yet, so the UI can hide the pill until the first segment is priced.
function pickCost(d) {
  if (!d) return null;
  const usd = d.cost_usd ?? null;
  const estimate = d.cost_estimate ?? null;
  if (usd == null && estimate == null) return null;
  return { usd, inr: d.cost_inr ?? null, exact: !!d.cost_exact,
    estimate, estimateInr: d.cost_estimate_inr ?? null, rate: d.usd_to_inr ?? null };
}

// Subscribes to a run's SSE stream and accumulates state for the run view:
//   events[]            — raw node events (pipeline graph + stepper)
//   sets {set_a,set_b}  — generation questions (from `question` + `set_done`)
//   gate                — "generation" | "rubric" (which gate is open)
//   rubricCards[]       — scored cards for the rubric gate (from `awaiting_human`)
//   phase/inRubric/now  — derived pipeline state (shared with the stepper/graph)
//   live                — a driver thread is attached on the server (else the run is stalled)
//   status              — running | awaiting_human | done | error
//   resume(decisions)   — apply gate decisions; recover() — re-drive a stalled run from its checkpoint
export function useAgentRun(runId) {
  const [events, setEvents] = useState([]);
  const [sets, setSets] = useState({});
  const [gate, setGate] = useState("generation");
  const [rubricCards, setRubricCards] = useState([]);
  const [criticScores, setCriticScores] = useState({}); // {qid: {band, points, max_points}} — live during scoring
  const [scoringQuestions, setScoringQuestions] = useState([]); // accepted set being scored (from `collected`)
  const [variantCards, setVariantCards] = useState([]);         // variants gate cards (from `awaiting_human`)
  const [variantScores, setVariantScores] = useState({});       // {variant_qid: {band, points, max_points}} live
  const [variantsByBase, setVariantsByBase] = useState({});     // {base_key: [variant, ...]} — live during generation
  const [perSetVariantScores, setPerSetVariantScores] = useState({}); // {set_label: {band, ...}}
  const [variantBases, setVariantBases] = useState([]);         // [{key, question_text, concept, set_label}]
  const [result, setResult] = useState(null);                   // terminal snapshot for the done summary
  const [runCost, setRunCost] = useState(null);                 // per-run cost, live (not just at done): {usd, inr, estimate, ...}
  const [awaitingHuman, setAwaitingHuman] = useState(false);
  const [status, setStatus] = useState("running");
  const [workflow, setWorkflow] = useState("");                 // "" until resolved → avoids a classroom-lane flash on reload of an interview run
  const [interviewMd, setInterviewMd] = useState("");           // Mock Interview md table (Feature 11)
  const [interviewCount, setInterviewCount] = useState(0);
  const [interviewQueue, setInterviewQueue] = useState([]);     // under-evidenced rows for the review gate (P3)
  const [interviewPublished, setInterviewPublished] = useState([]);  // auto-published rows (with companies), shown read-only at the gate
  const [interviewOutcomes, setInterviewOutcomes] = useState([]);    // extracted outcomes (transparency panel, P7)
  const [interviewPerSession, setInterviewPerSession] = useState([]);  // [{title, n}] per-session outcome coverage
  const [outcomeData, setOutcomeData] = useState(null);         // outcome-review gate (Feature F.2)
  const [splitData, setSplitData] = useState(null);             // editable split gate (Feature C)
  const [auditData, setAuditData] = useState(null);             // content-audit gate (Feature 12): {findings, summary}
  const [loopInfo, setLoopInfo] = useState({});                 // {rubric,variants}: {rounds,stop_reason,remaining_unmet,ceiling}
  const [live, setLive] = useState(true);
  const [stopping, setStopping] = useState(false);              // reviewer pause/cancel in flight (Feature 10)
  const esRef = useRef(null);
  const recoveredRef = useRef(false);

  const openStream = useCallback((rid) => {
    return api.streamRun(rid, (ev) => {
      if (ev.node === "stream") return; // keepalive / done sentinel
      setEvents((cur) => [...cur, ev]);
      // Close the stream once the run is terminal — the server has nothing more to send, and an
      // un-closed EventSource reconnects every ~3s forever (re-replaying the whole history each
      // time), which is the "run keeps going" symptom. `paused` is resumable, so leave it open.
      if (ev.node === "error" || ev.node === "cancelled") {
        esRef.current?.close();
      }
      // NOTE: `complete` is intentionally NOT closed here — it can be a stray/superseded event; its
      // handler below verifies the real run status via getRun before finalizing + closing the stream.
      if (ev.node === "split") {
        // Seed both columns the moment the split lands → topics are visible immediately (no gap).
        const p = ev.payload || {};
        setSets((cur) => ({
          set_a: cur.set_a || { set: "set_a", topics: p.set_a_topics || [], questions: [] },
          set_b: cur.set_b || { set: "set_b", topics: p.set_b_topics || [], questions: [] },
        }));
      } else if (ev.node === "plan") {
        const { set, outcomes } = ev.payload;
        setSets((cur) => ({ ...cur, [set]: { ...(cur[set] || { set, questions: [] }), outcomes } }));
      } else if (ev.node === "question") {
        const { set, question } = ev.payload;
        setSets((cur) => {
          const prev = cur[set] || { set, questions: [] };
          if (prev.done) return cur;
          return { ...cur, [set]: { ...prev, questions: [...prev.questions, question] } };
        });
      } else if (ev.node === "set_done" || ev.node === "pool_done") {
        // pool_done is the practice (Feature 8) analogue of set_done — same shape, keyed "pool".
        setSets((cur) => ({ ...cur, [ev.payload.set]: { ...ev.payload, done: true } }));
      } else if (ev.node === "collected") {
        if (Array.isArray(ev.payload.questions)) setScoringQuestions(ev.payload.questions);
      } else if (ev.node === "critic") {
        const { qid, band, points, max_points } = ev.payload;
        if (qid) setCriticScores((cur) => ({ ...cur, [qid]: { band, points, max_points } }));
      } else if (ev.node === "variant_bases") {
        if (Array.isArray(ev.payload.bases)) setVariantBases(ev.payload.bases);
      } else if (ev.node === "variant") {
        // Slot each streamed variant under its base question → live base→variants grouping.
        const { base, variant } = ev.payload;
        setVariantsByBase((cur) => {
          const prev = cur[base] || [];
          if (prev.some((v) => v.qid === variant.qid)) return cur;
          return { ...cur, [base]: [...prev, variant] };
        });
      } else if (ev.node === "outcomes") {
        // Mock Interview (Feature 11/P7): extracted outcomes + per-session coverage (transparency panel).
        if (Array.isArray(ev.payload.outcomes)) setInterviewOutcomes(ev.payload.outcomes);
        if (Array.isArray(ev.payload.per_session)) setInterviewPerSession(ev.payload.per_session);
      } else if (ev.node === "interview_export") {
        // Mock Interview (Feature 11): the harvested md table is carried on the export event.
        if (typeof ev.payload.md === "string") setInterviewMd(ev.payload.md);
        if (typeof ev.payload.count === "number") setInterviewCount(ev.payload.count);
      } else if (ev.node === "variant_critic") {
        const { qid, band, points, max_points } = ev.payload;
        if (qid) setVariantScores((cur) => ({ ...cur, [qid]: { band, points, max_points } }));
      } else if (ev.node === "rubric_loop") {
        setLoopInfo((cur) => ({ ...cur, rubric: ev.payload }));   // {rounds, stop_reason, remaining_unmet, ceiling}
      } else if (ev.node === "variants_loop") {
        setLoopInfo((cur) => ({ ...cur, variants: ev.payload }));
      } else if (ev.node === "awaiting_human") {
        const g = ev.payload.gate || "generation";
        setGate(g);
        if (ev.payload.workflow) setWorkflow(ev.payload.workflow);
        if (g === "interview" && Array.isArray(ev.payload.cards)) setInterviewQueue(ev.payload.cards);
        if (g === "interview" && Array.isArray(ev.payload.published)) setInterviewPublished(ev.payload.published);
        if (g === "outcomes") setOutcomeData({
          outcomes: ev.payload.outcomes || {},
          replanRound: ev.payload.replan_round || 0,
          maxReplan: ev.payload.max_replan || 0,
        });
        if (g === "split") setSplitData({
          sections: ev.payload.sections || [], set_a: ev.payload.set_a || [], set_b: ev.payload.set_b || [],
        });
        if (g === "audit") setAuditData({
          findings: ev.payload.findings || [], summary: ev.payload.summary || {},
          sourceAllowlist: ev.payload.source_allowlist || [],
          round: ev.payload.round || 0, maxRounds: ev.payload.max_rounds || 0,
        });
        if (g === "rubric" && Array.isArray(ev.payload.cards)) setRubricCards(ev.payload.cards);
        if (g === "variants") {
          if (Array.isArray(ev.payload.cards)) setVariantCards(ev.payload.cards);
          if (Array.isArray(ev.payload.bases)) setVariantBases(ev.payload.bases);
          if (ev.payload.set_scores) setPerSetVariantScores(ev.payload.set_scores);
        }
        setAwaitingHuman(true);
        setStatus("awaiting_human");
        setLive(true);
        // Parking at a gate ends a driver segment → the run cost is now priced. Refresh it so the
        // per-run cost pill shows the cost-so-far at the gate (e.g. the audit review), not only at done.
        api.getRun(rid).then((d) => setRunCost((c) => pickCost(d) || c)).catch(() => {});
      } else if (ev.node === "finalize" || ev.node === "export") {
        setAwaitingHuman(false);   // a phase resumed past its gate → no action pending
      } else if (ev.node === "complete") {
        // A `complete` can be spurious (a superseded/duplicate driver emitted it mid-run). Trust the
        // authoritative run status: finalize + close ONLY if the server says the run is truly terminal.
        // Otherwise the run is still parked at a gate — ignore this event and keep streaming.
        api.getRun(rid).then((d) => {
          setRunCost((c) => pickCost(d) || c);
          if (d.status === "done" || d.status === "error") {
            setStatus("done"); setAwaitingHuman(false); setStopping(false); setResult(d);
            esRef.current?.close();
          }
        }).catch(() => {});
      } else if (ev.node === "paused") {         // reviewer pause landed (Feature 10) — resumable
        setStatus("paused"); setLive(false); setAwaitingHuman(false); setStopping(false);
      } else if (ev.node === "cancelled") {      // reviewer cancel landed (Feature 10) — abandoned
        setStatus("dismissed"); setLive(false); setAwaitingHuman(false); setStopping(false);
      } else if (ev.node === "error") {
        setStatus("error");
        setAwaitingHuman(false);
        setStopping(false);
      }
    }, () => setEvents([]));
    // ↑ onOpen: the server replays the FULL history on every (re)connect, so clear the raw-event
    //   buffer here and let the replay rebuild it — otherwise a reconnect appends the whole history
    //   again and `events` grows without bound. The qid-keyed accumulators (sets/cards) are
    //   idempotent under replay, so only the raw buffer needs resetting.
  }, []);

  useEffect(() => {
    if (!runId) return;
    setEvents([]); setSets({}); setGate("generation"); setRubricCards([]);
    setCriticScores({}); setScoringQuestions([]);
    setVariantCards([]); setVariantScores({}); setVariantsByBase({}); setPerSetVariantScores({}); setVariantBases([]);
    setResult(null); setAwaitingHuman(false); setStatus("running"); setWorkflow(""); setLive(true);
    setStopping(false); setInterviewMd(""); setInterviewCount(0); setInterviewQueue([]); setInterviewPublished([]);
    setInterviewOutcomes([]); setInterviewPerSession([]); setOutcomeData(null); setSplitData(null);
    setAuditData(null);
    setLoopInfo({});
    setRunCost(null);
    recoveredRef.current = false;

    // Check the run's server-side state first: a stalled run (running but no live driver) is
    // auto-recovered from the LangGraph checkpoint before we attach the stream.
    api.getRun(runId).then((d) => {
      const terminal = d.status === "done" || d.status === "error";
      if (d.status) setStatus(d.status);
      if (d.workflow) setWorkflow(d.workflow);
      setLive(!!d.live);
      setRunCost(pickCost(d));      // per-run cost so far (available at any status, not just done)
      if (terminal) setResult(d);   // authoritative snapshot for the done summary (no live-status race)
      // Parked at a gate → seed the gate FROM THE CHECKPOINT (`d.gate` from get_interrupt_payload),
      // not just from the SSE replay. The `awaiting_human` SSE event is written by an async batch
      // writer, so a server kill at the interrupt can lose it; the checkpoint is authoritative, so the
      // gate always renders on reload (fixes the "stuck at Generating & scoring variants" bug).
      if (d.status === "awaiting_human" && d.gate) {
        const g = d.gate;
        setGate(g.gate || "generation");
        setAwaitingHuman(true);
        if (g.gate === "rubric" && Array.isArray(g.cards)) setRubricCards(g.cards);
        if (g.gate === "variants") {
          if (Array.isArray(g.cards)) setVariantCards(g.cards);
          if (Array.isArray(g.bases)) setVariantBases(g.bases);
          if (g.set_scores) setPerSetVariantScores(g.set_scores);
        }
        if (g.gate === "outcomes") setOutcomeData({
          outcomes: g.outcomes || {}, replanRound: g.replan_round || 0, maxReplan: g.max_replan || 0,
        });
        if (g.gate === "split") setSplitData({ sections: g.sections || [], set_a: g.set_a || [], set_b: g.set_b || [] });
        if (g.gate === "audit") setAuditData({ findings: g.findings || [], summary: g.summary || {}, sourceAllowlist: g.source_allowlist || [], round: g.round || 0, maxRounds: g.max_rounds || 0 });
        if (g.gate === "interview") {
          if (Array.isArray(g.cards)) setInterviewQueue(g.cards);
          if (Array.isArray(g.published)) setInterviewPublished(g.published);
        }
      }
      // Auto-recover ONLY genuinely orphaned runs — status still `running`/`stalled` but no live
      // driver (e.g. a server restart killed the thread). Explicitly NOT auto-recovered:
      //   • `awaiting_human` — parked at a gate; its gate renders from the durable SSE replay, and
      //     re-driving would race the reviewer's submit and break the review→export flow.
      //   • `paused` / `dismissed` — the reviewer intentionally stopped (Feature 10); auto-resuming
      //     would undo their pause/cancel. A paused run only resumes via the explicit Resume button.
      const recoverable = d.status === "running" || d.status === "stalled";
      if (recoverable && d.live === false && !recoveredRef.current) {
        recoveredRef.current = true;
        api.recoverRun(runId).then(() => setLive(true)).catch(() => {});
      }
    }).catch(() => {});

    const es = openStream(runId);
    esRef.current = es;
    return () => es.close();
  }, [runId, openStream]);

  const resume = useCallback(async (decisions) => {
    await api.resumeRun(runId, decisions);
    setAwaitingHuman(false);
    setStatus("running");
    setLive(true);
    // A prior (possibly stray) `complete`/terminal may have closed the stream; reopen it so the gate
    // submit shows live progress instead of the UI appearing to do nothing (the "nothing happens" bug).
    if (!esRef.current || esRef.current.readyState === 2) esRef.current = openStream(runId);
  }, [runId, openStream]);

  const recover = useCallback(async () => {
    await api.recoverRun(runId);
    setStatus("running");
    setLive(true);
    setStopping(false);
  }, [runId]);

  // Feature 10 — reviewer stop. The driver stops at the next node boundary and emits `paused`/
  // `cancelled`, which flips status above; we set `stopping` for the transient "Pausing…" affordance.
  const pause = useCallback(async () => {
    setStopping(true);
    try { await api.pauseRun(runId); } catch { setStopping(false); }
  }, [runId]);
  const cancel = useCallback(async () => {
    setStopping(true);
    try {
      const r = await api.cancelRun(runId);
      // A live run is signalled → the driver emits `cancelled` (handled above). A parked/paused run
      // is dismissed directly with no driver to emit, so reflect it here.
      if (!r.stopping) { setStatus("dismissed"); setLive(false); setStopping(false); }
    } catch { setStopping(false); }
  }, [runId]);

  // While the run is live and not yet terminal, refresh the per-run cost every ~20s so the header pill
  // tracks a long run (cost accrues per driver segment). Cheap: one getRun; stops once terminal.
  useEffect(() => {
    if (!runId || !live || status === "done" || status === "error") return;
    const t = setInterval(() => {
      api.getRun(runId).then((d) => setRunCost((c) => pickCost(d) || c)).catch(() => {});
    }, 20000);
    return () => clearInterval(t);
  }, [runId, live, status]);

  const { phase, inRubric, inVariants, now, singleSet, emptySet, isPractice, isInterview, isAudit, variantGate, rubricGate } = derivePipeline(events, workflow);
  return {
    events, sets, gate, rubricCards, criticScores, scoringQuestions,
    variantCards, variantScores, variantsByBase, perSetVariantScores, variantBases, result, runCost,
    awaitingHuman, status, workflow, live, stopping, phase, inRubric, inVariants, now, singleSet, emptySet,
    isPractice, isInterview, isAudit, variantGate, rubricGate, pool: sets.pool, interviewMd, interviewCount, interviewQueue, interviewPublished,
    interviewOutcomes, interviewPerSession, outcomeData, splitData, auditData, loopInfo,
    resume, recover, pause, cancel,
  };
}
