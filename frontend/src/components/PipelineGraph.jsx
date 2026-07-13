import { useEffect, useMemo, useRef } from "react";
import {
  ReactFlow, ReactFlowProvider, Background, Controls, Handle, Position, useReactFlow,
} from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import { derivePipeline } from "../lib/pipelineState.js";

// Low-level live flow diagram of the agent pipeline:
//   Assemble → Split → ⟨per set: Plan → Generate → Check ⟲ Refine⟩ → Review → Done
// The concept-check ⟲ refine loop is drawn as an explicit arc (Refine → back to Check) that
// animates while a set is looping; the Check node always shows the round count so the looping
// stays legible even after the run finishes. All derived from the SSE events each node emits.

const ORDER = ["plan", "gen", "check", "refine"]; // sub-step order within a set

// Per-set status: which sub-steps are done/active, the loop round, and whether refine ever ran.
function setStatus(events, setKey) {
  let cur = -1, round = 0, done = false, refined = false;
  for (const ev of events) {
    if (ev.payload?.set !== setKey) continue;
    switch (ev.node) {
      case "plan": cur = Math.max(cur, 0); break;
      case "question":
      case "generator": cur = Math.max(cur, 1); break;
      case "concept_check": cur = 2; round = ev.payload.round || round; break;
      case "refine": cur = 3; round = ev.payload.round || round; refined = true; break;
      case "set_done": case "pool_done": done = true; round = ev.payload.rounds || round; break;
      default: break;
    }
  }
  const stat = (i) => (done ? "done" : cur < 0 ? "pending" : i < cur ? "done" : i === cur ? "active" : "pending");
  // A set can finish having looped only through Check (no Refine needed). Mark Refine "skipped"
  // (muted) in that case so the row reads sensibly instead of leaving it forever "pending".
  const refineStatus = refined ? stat(3) : (done ? "skip" : stat(3));
  return {
    plan: stat(0), gen: stat(1), check: stat(2), refine: refineStatus,
    round, refined, done,
    looping: cur === 3 && !done,            // actively refining → animate the loop arc
  };
}

function topStatus(events) {
  let assemble = "pending", split = "pending", accept = "pending";
  let sawCritic = false, sawOptimizer = false, rubricDone = false, rubricGate = false, rubricFinalized = false;
  let sawVariant = false, sawVariantOpt = false, variantGate = false, exported = false, completed = false;
  let round = 0, vround = 0;
  for (const ev of events) {
    if (ev.node === "assemble") assemble = "done";
    else if (ev.node === "split") split = "done";
    else if (ev.node === "collected") accept = "done";
    else if (ev.node === "awaiting_human") {
      const g = ev.payload?.gate || "generation";
      if (g === "generation" && accept !== "done") accept = "active";
      if (g === "rubric") rubricGate = true;
      if (g === "variants") variantGate = true;
    } else if (ev.node === "critic") { sawCritic = true; round = Math.max(round, ev.payload?.round || 0); }
    else if (ev.node === "optimizer") sawOptimizer = true;
    else if (ev.node === "rubric_done") rubricDone = true;
    else if (ev.node === "finalize") rubricFinalized = true;
    else if (ev.node === "variant" || ev.node === "variant_generator" || ev.node === "variants_generated") sawVariant = true;
    else if (ev.node === "variant_critic") { vround = Math.max(vround, ev.payload?.round || 0); }
    else if (ev.node === "variant_optimizer") sawVariantOpt = true;
    else if (ev.node === "export") exported = true;
    else if (ev.node === "complete") completed = true;
  }
  const doneAll = exported || completed;
  const rubricPast = rubricFinalized || sawVariant || variantGate || doneAll;
  const vPast = variantGate || doneAll;
  return {
    assemble, split, accept,
    evaluate: rubricPast ? "done" : sawCritic ? "active" : "pending",
    optimize: sawOptimizer ? (rubricPast ? "done" : "active") : (rubricPast ? "skip" : "pending"),
    review: rubricPast ? "done" : rubricGate ? "active" : "pending",
    variants: vPast ? "done" : sawVariant ? "active" : "pending",
    variantReview: doneAll ? "done" : variantGate ? "active" : "pending",
    done: doneAll ? "done" : "pending",
    round, vround, sawOptimizer, sawVariant, sawVariantOpt,
    looping: sawOptimizer && !rubricPast, vlooping: sawVariantOpt && !vPast,
  };
}

function StageNode({ data }) {
  return (
    <div className={"flow-node flow-" + data.status}>
      <Handle type="target" position={Position.Left} />
      <Handle id="loop-tgt" type="target" position={Position.Top} />
      <Handle id="loop-src" type="source" position={Position.Top} />
      <div className="flow-title">{data.title}</div>
      {data.badge && <div className="flow-badge">{data.badge}</div>}
      <Handle type="source" position={Position.Right} />
    </div>
  );
}
function GroupLabel({ data }) {
  return <div className="flow-group">{data.title}</div>;
}
const nodeTypes = { stage: StageNode, group: GroupLabel };

// Which node ids belong to each phase — used to auto-focus the relevant cluster as the run advances.
const GEN_NODES = ["assemble", "split", "plan_a", "gen_a", "check_a", "refine_a",
  "plan_b", "gen_b", "check_b", "refine_b", "accept"];
const RUBRIC_NODES = ["accept", "evaluate", "optimize", "review"];
const VARIANT_NODES = ["review", "variants", "variant_review", "done"];
// MCQ Practice (Feature 8.1): single Pool lane, no split, no variants — its own focus clusters.
const PRACTICE_GEN_NODES = ["assemble", "plan_p", "gen_p", "check_p", "refine_p", "accept"];
const PRACTICE_RUBRIC_NODES = ["accept", "evaluate", "optimize", "review"];
const PRACTICE_LAST_NODES = ["review", "export", "done"];

function Flow({ events }) {
  const { fitView } = useReactFlow();
  const { phase, isPractice } = derivePipeline(events);
  const wrapRef = useRef(null);

  const clusterIds = (ph) => {
    const sets = isPractice
      ? { generation: PRACTICE_GEN_NODES, rubric: PRACTICE_RUBRIC_NODES, last: PRACTICE_LAST_NODES }
      : { generation: GEN_NODES, rubric: RUBRIC_NODES, last: VARIANT_NODES };
    return (ph === "generation" ? sets.generation : ph === "rubric" ? sets.rubric : sets.last).map((id) => ({ id }));
  };

  // Re-fit whenever the phase changes so the active cluster is always on-screen (fixes the
  // mount-only fitView bug where later nodes appeared off-canvas and the graph looked empty).
  useEffect(() => {
    const t = setTimeout(() => { try { fitView({ nodes: clusterIds(phase), duration: 500, padding: 0.2 }); } catch { /* nodes not mounted yet */ } }, 60);
    return () => clearTimeout(t);
  }, [phase, fitView]);

  // Visibility-aware fit: React Flow can't measure a hidden container (the graph lives in a
  // <details> panel). When the wrapper first gains width (panel opened / mounted), fit the active
  // cluster — without this the canvas renders blank. Also handles window/layout resizes.
  useEffect(() => {
    const el = wrapRef.current;
    if (!el || typeof ResizeObserver === "undefined") return;
    let prev = el.clientWidth;
    const ro = new ResizeObserver(() => {
      const w = el.clientWidth;
      if (w > 0 && prev === 0) {  // 0 → visible: fit now that the canvas can be measured
        try { fitView({ nodes: clusterIds(phase), padding: 0.2 }); } catch { /* not mounted yet */ }
      }
      prev = w;
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, [phase, fitView]);

  const { nodes, edges } = useMemo(() => {
    const top = topStatus(events);

    // ── MCQ Practice topology (Feature 8.1): one Pool lane, no Split / Set A-B, no Variants ──
    if (isPractice) {
      const P = setStatus(events, "pool");
      const y = 165;
      const exported = events.some((e) => e.node === "export") || events.some((e) => e.node === "complete");
      const stageN = (id, title, x, status, badge) => ({ id, type: "stage", position: { x, y }, data: { title, status, badge } });
      const grp = (id, title, x, gy) => ({ id, type: "group", position: { x, y: gy }, data: { title }, selectable: false });
      const checkBadgeP = P.round ? (P.done ? `×${P.round} rounds` : `round ${P.round}`) : undefined;
      const refineBadgeP = P.refined ? (P.done ? `×${P.round}` : `round ${P.round}`) : (P.refine === "skip" ? "none needed" : undefined);
      const evalBadgeP = top.round ? (top.evaluate === "done" ? `×${top.round} rounds` : `round ${top.round}`) : undefined;
      const exportStatus = exported ? "done" : (top.review === "done" ? "active" : "pending");
      const pnodes = [
        stageN("assemble", "Assemble", 0, top.assemble),
        grp("lbl_pool", "Pool · whole session", 150, y - 30),
        stageN("plan_p", "Plan", 200, P.plan), stageN("gen_p", "Generate", 360, P.gen),
        stageN("check_p", "Check", 520, P.check, checkBadgeP), stageN("refine_p", "Refine", 680, P.refine, refineBadgeP),
        grp("lbl_grub", "Rubric", 880, y - 30),
        stageN("accept", "Accept", 880, top.accept),
        stageN("evaluate", "Evaluate", 1040, top.evaluate, evalBadgeP),
        stageN("optimize", "Optimize", 1200, top.optimize, top.sawOptimizer ? "ran" : (top.optimize === "skip" ? "none needed" : undefined)),
        stageN("review", "Rubric review", 1370, top.review),
        stageN("export", "Export", 1560, exportStatus),
        stageN("done", "Done", 1720, top.done),
      ];
      const fwdP = (s, t, on) => ({ id: `${s}-${t}`, source: s, target: t, animated: false,
        style: { stroke: on ? "#6366f1" : "#cbd5e1", strokeWidth: on ? 2 : 1.5 } });
      const loopP = (id, src, tgt, on, label) => ({ id, source: src, sourceHandle: "loop-src", target: tgt, targetHandle: "loop-tgt",
        type: "smoothstep", animated: on, label, labelStyle: { fill: "#7c3aed", fontWeight: 600, fontSize: 11 },
        labelBgStyle: { fill: "#f5f3ff" }, style: { stroke: on ? "#7c3aed" : "#e2e8f0", strokeWidth: 1.8, strokeDasharray: "5 4" } });
      const pedges = [
        fwdP("assemble", "plan_p", P.plan !== "pending"),
        fwdP("plan_p", "gen_p", P.gen !== "pending"),
        fwdP("gen_p", "check_p", P.check !== "pending"),
        fwdP("check_p", "refine_p", P.refined || P.refine === "active"),
        loopP("loop_pool", "refine_p", "check_p", P.looping, "↺ retry"),
        fwdP("check_p", "accept", P.done),
        fwdP("accept", "evaluate", top.evaluate !== "pending"),
        fwdP("evaluate", "optimize", top.sawOptimizer),
        loopP("loop_rubric", "optimize", "evaluate", top.looping, "↺ re-score"),
        fwdP("evaluate", "review", top.review !== "pending"),
        fwdP("review", "export", exportStatus !== "pending"),
        fwdP("export", "done", top.done !== "pending"),
      ];
      return { nodes: pnodes, edges: pedges };
    }

    const emptySet = derivePipeline(events).emptySet;   // single-set run → mark the empty half skipped
    const skipAll = (S) => ({ plan: "skip", gen: "skip", check: "skip", refine: "skip",
      round: 0, refined: false, done: false, looping: false });
    const A = emptySet === "set_a" ? skipAll() : setStatus(events, "set_a");
    const B = emptySet === "set_b" ? skipAll() : setStatus(events, "set_b");
    const rowY = { set_a: 70, set_b: 260 };

    const stage = (id, title, x, y, status, badge) => ({
      id, type: "stage", position: { x, y }, data: { title, status, badge },
    });
    const group = (id, title, x, y) => ({ id, type: "group", position: { x, y }, data: { title }, selectable: false });

    // Check node always carries the round count; Refine carries it while/after refining.
    const checkBadge = (S) => (S.round ? (S.done ? `×${S.round} rounds` : `round ${S.round}`) : undefined);
    const refineBadge = (S) => (S.refined ? (S.done ? `×${S.round}` : `round ${S.round}`) : (S.refine === "skip" ? "none needed" : undefined));

    const setNodes = (key, S) => {
      const y = rowY[key];
      const p = key === "set_a" ? "a" : "b";
      return [
        group(`lbl_${p}`, key === "set_a" ? "Set A" : "Set B", 300, y - 30),
        stage(`plan_${p}`, "Plan", 360, y, S.plan),
        stage(`gen_${p}`, "Generate", 500, y, S.gen),
        stage(`check_${p}`, "Check", 660, y, S.check, checkBadge(S)),
        stage(`refine_${p}`, "Refine", 820, y, S.refine, refineBadge(S)),
      ];
    };

    const evalBadge = top.round ? (top.evaluate === "done" ? `×${top.round} rounds` : `round ${top.round}`) : undefined;
    const optBadge = top.sawOptimizer ? "ran" : (top.optimize === "skip" ? "none needed" : undefined);

    const nodes = [
      stage("assemble", "Assemble", 0, 165, top.assemble),
      stage("split", "Split", 150, 165, top.split),
      ...setNodes("set_a", A),
      ...setNodes("set_b", B),
      group("lbl_gen", "Generation", 1010, 139),
      stage("accept", "Accept", 1010, 165, top.accept),
      group("lbl_rubric", "Rubric", 1160, 139),
      stage("evaluate", "Evaluate", 1160, 165, top.evaluate, evalBadge),
      stage("optimize", "Optimize", 1320, 165, top.optimize, optBadge),
      stage("review", "Rubric review", 1490, 165, top.review),
      group("lbl_variants", "Variants", 1670, 139),
      stage("variants", "Variants", 1670, 165, top.variants,
        top.vround ? `×${top.vround}` : (top.sawVariantOpt ? "scored+fixed" : undefined)),
      stage("variant_review", "Variant review", 1840, 165, top.variantReview),
      stage("done", "Done", 2020, 165, top.done),
    ];

    const fwd = (s, t, on) => ({
      id: `${s}-${t}`, source: s, target: t, animated: false,
      style: { stroke: on ? "#6366f1" : "#cbd5e1", strokeWidth: on ? 2 : 1.5 },
    });
    const setEdges = (key, S) => {
      const p = key === "set_a" ? "a" : "b";
      const live = !S.done && S.plan !== "pending";
      return [
        fwd("split", `plan_${p}`, live),
        fwd(`plan_${p}`, `gen_${p}`, S.gen !== "pending"),
        fwd(`gen_${p}`, `check_${p}`, S.check !== "pending"),
        fwd(`check_${p}`, `refine_${p}`, S.refined || S.refine === "active"),
        // The loop: Refine → back to Check, arcing over the top, animated while looping.
        {
          id: `loop_${p}`, source: `refine_${p}`, sourceHandle: "loop-src",
          target: `check_${p}`, targetHandle: "loop-tgt", type: "smoothstep",
          animated: S.looping, label: "↺ retry",
          labelStyle: { fill: "#7c3aed", fontWeight: 600, fontSize: 11 },
          labelBgStyle: { fill: "#f5f3ff" },
          style: { stroke: S.refined ? "#7c3aed" : "#e2e8f0", strokeWidth: 1.8, strokeDasharray: "5 4" },
        },
        fwd(`check_${p}`, "accept", S.done),
      ];
    };

    const loopArc = (id, src, tgt, on, label) => ({
      id, source: src, sourceHandle: "loop-src", target: tgt, targetHandle: "loop-tgt",
      type: "smoothstep", animated: on, label,
      labelStyle: { fill: "#7c3aed", fontWeight: 600, fontSize: 11 }, labelBgStyle: { fill: "#f5f3ff" },
      style: { stroke: on ? "#7c3aed" : "#e2e8f0", strokeWidth: 1.8, strokeDasharray: "5 4" },
    });

    const edges = [
      fwd("assemble", "split", top.split !== "pending"),
      ...setEdges("set_a", A),
      ...setEdges("set_b", B),
      // Rubric phase: Accept → Evaluate ⟲ Optimize → Rubric review
      fwd("accept", "evaluate", top.evaluate !== "pending"),
      fwd("evaluate", "optimize", top.sawOptimizer),
      loopArc("loop_rubric", "optimize", "evaluate", top.looping, "↺ re-score"),
      fwd("evaluate", "review", top.review !== "pending"),
      // Variants phase: Rubric review → Variants (score ⟲ fix) → Variant review → Done
      fwd("review", "variants", top.variants !== "pending"),
      loopArc("loop_variants", "variants", "variants", top.vlooping, "⟲ score+fix"),
      fwd("variants", "variant_review", top.variantReview !== "pending"),
      fwd("variant_review", "done", top.done !== "pending"),
    ];
    return { nodes, edges };
  }, [events, isPractice]);

  return (
    <div className="card flow-card">
      <h2 className="section-title">Pipeline detail</h2>
      <p className="flow-hint">
        {isPractice ? (
          <>One <strong>whole-session pool</strong> (no Set 1 / Set 2): generation loops
          <strong> Check ⟲ Refine</strong>, the rubric phase loops <strong>Evaluate ⟲ Optimize</strong>,
          then it exports the practice quiz — <strong>no variants</strong>. The view follows the active stage.</>
        ) : (
          <>Generation loops <strong>Check ⟲ Refine</strong> per set; the rubric phase loops
          <strong> Evaluate ⟲ Optimize</strong>; then the <strong>Variants</strong> phase generates 8 typed
          variants per approved question, rubric-checks them, and exports. The view follows the active stage.</>
        )}
      </p>
      <div className="flow-wrap" ref={wrapRef}>
        <ReactFlow
          nodes={nodes} edges={edges} nodeTypes={nodeTypes}
          fitView fitViewOptions={{ padding: 0.2 }}
          minZoom={0.2}
          nodesDraggable={false} nodesConnectable={false} elementsSelectable={false}
          proOptions={{ hideAttribution: true }}
        >
          <Background gap={16} color="#e2e8f0" />
          <Controls showInteractive={false} />
        </ReactFlow>
      </div>
    </div>
  );
}

export default function PipelineGraph({ events }) {
  // ReactFlowProvider gives the inner Flow access to the imperative `fitView` for phase auto-focus.
  return (
    <ReactFlowProvider>
      <Flow events={events} />
    </ReactFlowProvider>
  );
}
