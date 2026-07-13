import { useState } from "react";
import Markdown from "./Markdown.jsx";
import RejectBox from "./RejectBox.jsx";
import ImproveBox from "./ImproveBox.jsx";

// One variant, rendered inside its base group. Works in two modes:
//   • live scoring (no onDecide)  → read-only, band fills in from `score` (⏳ → colour)
//   • variants gate (onDecide set) → shows failed checkpoints + briefing + Approve/Improve/Reject
// `q` is the variant question; `vtypeLabel` its variant-type label; `card` (gate only) carries the
// failed checkpoints + briefing + category breakdown. Improve (Feature 6): feedback → rewrite → memory.
export default function VariantCard({ q, vtypeLabel, score, card, decision, onDecide, onReset, onImprove }) {
  const [improving, setImproving] = useState(false);
  const [rejecting, setRejecting] = useState(false);

  const action = decision?.action;
  // Show the accepted "improve" rewrite in place of the original so the change is visible + sticks.
  const isImproved = action === "improve" && decision.edited;
  const view = isImproved ? { ...q, ...decision.edited } : q;

  const correct = (view.correct_option || "").split(",").map((s) => s.trim());
  const hasCode = view.code && String(view.code).trim().toUpperCase() !== "NA";
  const optionless = !view.options || Object.keys(view.options).length === 0;
  // Prefer the post-improve re-score (Item 4) so a fixed variant's band refreshes immediately.
  const rescore = decision?.score;
  const band = rescore?.band || score?.band || card?.band;
  const interactive = !!onDecide;

  const pts = rescore?.points != null ? `${rescore.points}/${rescore.max_points || 25}`
    : score?.points != null ? `${score.points}/${score.max_points || 25}`
    : card ? `${card.points}/${card.max_points}` : "";
  const chip = band
    ? { cls: "band-chip band-" + band, text: `${band.toUpperCase()}${pts ? ` · ${pts}` : ""}` }
    : { cls: "band-chip band-pending", text: "⏳ evaluating…" };

  const needsDecision = interactive && card && card.pass === false && !action;

  return (
    <div className={"qcard vcard" + (band ? " band-" + band : " scoring") + (action ? " decided-" + action : "")
      + (needsDecision ? " needs-decision" : "")}>
      <div className="qcard-head">
        {needsDecision && <span className="attn-chip">⚠ fix</span>}
        <span className="chip chip-type">{vtypeLabel || q.variant_type || "variant"}</span>
        {isImproved && <span className="badge badge-ok">✎ improved</span>}
        <span className="spacer" />
        <span className={chip.cls}>{chip.text}</span>
      </div>

      <div className="q-text prose"><Markdown>{view.question_text}</Markdown></div>

      {hasCode && (
        <pre className="q-code"><code>{view.code}</code></pre>
      )}
      {hasCode && view.code_language && view.code_language !== "NA" && (
        <div className="q-codelang muted">{view.code_language}</div>
      )}

      {!optionless && (
        <ul className="q-options">
          {Object.entries(view.options || {}).map(([k, v]) => (
            <li key={k} className={correct.includes(k) ? "opt-correct" : ""}>
              <code>{k}</code> {v} {correct.includes(k) && <span className="opt-tick">✓</span>}
            </li>
          ))}
        </ul>
      )}
      {optionless && view.expected_output != null && view.expected_output !== "" && (
        <div className="q-output"><strong>Expected output:</strong> <code>{view.expected_output}</code></div>
      )}
      {view.explanation && <div className="q-expl"><strong>Why:</strong> {view.explanation}</div>}

      {card?.failed_checkpoints?.length > 0 && (
        <div className="briefing">
          {card.briefing?.summary && <p className="brief-summary">⚠ {card.briefing.summary}</p>}
          {card.briefing?.suggested_fix && <p className="brief-fix">💡 {card.briefing.suggested_fix}</p>}
          <details className="failed-cps">
            <summary>{card.failed_checkpoints.length} issue(s)</summary>
            <ul>
              {card.failed_checkpoints.map((c, i) => (
                <li key={c.id || i}><code>{c.id}</code> {c.name} — {c.reason}</li>
              ))}
            </ul>
          </details>
        </div>
      )}

      {interactive && (
        /* `improving` first → "Improve again" chains from the current `view`, not the original (Items 1 & 7). */
        improving ? (
          <ImproveBox original={view}
            onImprove={(fb) => onImprove(view, fb)}
            onConfirm={({ improved, feedback, score: newScore }) => {
              onDecide({ qid: q.qid, action: "improve", edited: improved, feedback_text: feedback, score: newScore });
              setImproving(false);
            }}
            onCancel={() => setImproving(false)}
          />
        ) : rejecting ? (
          <RejectBox
            onConfirm={({ rejection_reasons, feedback_text }) => {
              onDecide({ qid: q.qid, action: "reject", rejection_reasons, feedback_text });
              setRejecting(false);
            }}
            onCancel={() => setRejecting(false)}
          />
        ) : action ? (
          <div className="qcard-decided">
            <div className="qcard-actions">
              <span className={"decided-tag decided-" + action}>
                {action === "improve" ? "✓ accepted · improved" : action === "approve" ? "✓ approved" : action}
              </span>
              {action === "improve" && (
                <button className="btn btn-sm" onClick={() => setImproving(true)} disabled={!onImprove}>Improve again</button>
              )}
              {onReset && <button className="btn btn-sm btn-ghost" onClick={() => onReset(q.qid)}>Change ↺</button>}
            </div>
            {(decision.feedback_text || (decision.rejection_reasons || []).length > 0) && (
              <div className="decided-note muted">
                {action === "improve" ? "Improved" : "Reason"}: “{[...(decision.rejection_reasons || []), decision.feedback_text].filter(Boolean).join("; ")}”
              </div>
            )}
          </div>
        ) : (
          <div className="qcard-actions">
            <button className="btn btn-sm btn-ok" onClick={() => onDecide({ qid: q.qid, action: "approve" })}>Approve</button>
            <button className="btn btn-sm" onClick={() => setImproving(true)} disabled={!onImprove}>Improve</button>
            <button className="btn btn-sm btn-danger" onClick={() => setRejecting(true)}>Reject</button>
          </div>
        )
      )}
    </div>
  );
}
