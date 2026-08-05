// Surfaces WHY the auto-refine loops (rubric + variants) stopped — the backend emits
// `rubric_loop` / `variants_loop` with {rounds, stop_reason, remaining_unmet, ceiling}.
// stop_reason ∈ { converged | no_improvement | ceiling }. Without this the UI shows a round
// count but never whether every checkpoint actually passed.

const REASON = {
  converged:      { icon: "✅", tone: "ok",   label: "all checkpoints passed" },
  no_improvement: { icon: "⚠️", tone: "warn", label: "stopped — no further improvement" },
  ceiling:        { icon: "⚠️", tone: "warn", label: "hit the round limit" },
};

function Line({ name, info }) {
  if (!info) return null;
  const r = REASON[info.stop_reason] || { icon: "•", tone: "warn", label: info.stop_reason || "stopped" };
  const unmet = Number(info.remaining_unmet || 0);
  const rounds = info.rounds;
  const ceiling = info.ceiling;
  return (
    <div className={`loop-line loop-${r.tone}`}>
      <span className="loop-icon">{r.icon}</span>
      <span className="loop-name">{name}</span>
      <span className="loop-detail">
        {r.label} in {rounds} round{rounds === 1 ? "" : "s"}
        {r.tone === "warn" && ` (of ${ceiling} max)`}
        {unmet > 0 && ` — ${unmet} checkpoint${unmet === 1 ? "" : "s"} still failing → sent to review`}
      </span>
    </div>
  );
}

export default function LoopSummary({ loopInfo }) {
  if (!loopInfo || (!loopInfo.rubric && !loopInfo.variants)) return null;
  return (
    <div className="card loop-summary">
      <div className="loop-summary-title">Auto-refine loops</div>
      <Line name="Rubric" info={loopInfo.rubric} />
      <Line name="Variants" info={loopInfo.variants} />
    </div>
  );
}
