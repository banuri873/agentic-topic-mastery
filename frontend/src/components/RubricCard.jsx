import { useState } from "react";
import Markdown from "./Markdown.jsx";
import RejectBox from "./RejectBox.jsx";
import ImproveBox from "./ImproveBox.jsx";

// One rubric-scored question at the rubric gate. Shows the traffic-light band, the per-category
// breakdown, the failed checkpoints with the plain-language briefing, and Approve / Improve / Reject
// controls. Reports the decision back via onDecide({ qid, action, edited?, rejection_reasons?, feedback_text? }).
// Improve (Feature 6): feedback → LLM rewrite → memory.
export default function RubricCard({ card, decision, onDecide, onReset, onImprove }) {
  const q = card.question;
  const [improving, setImproving] = useState(false);
  const [rejecting, setRejecting] = useState(false);

  const action = decision?.action;
  // Show the accepted "improve" rewrite in place of the original so the change is visible + sticks.
  const isImproved = action === "improve" && decision.edited;
  const view = isImproved ? { ...q, ...decision.edited } : q;

  const correct = (view.correct_option || "").split(",").map((s) => s.trim());
  const hasCode = view.code && String(view.code).trim().toUpperCase() !== "NA";
  const optionless = !view.options || Object.keys(view.options).length === 0;
  // Prefer the post-improve re-score (Item 4) so a fixed question's band refreshes immediately.
  const sc = decision?.score;
  const band = sc?.band || card.band || "red";
  const points = sc?.points ?? card.points;
  const maxPoints = sc?.max_points ?? card.max_points;
  const needsDecision = card.pass === false && !action;

  return (
    <div className={"qcard rcard band-" + band + (action ? " decided-" + action : "")
      + (needsDecision ? " needs-decision" : "")}>
      <div className="qcard-head">
        {needsDecision && <span className="attn-chip">⚠ needs your decision</span>}
        <span className="chip">{q.covers_concept || q.learning_outcome}</span>
        {isImproved && <span className="badge badge-ok">✎ improved</span>}
        <span className="spacer" />
        <span className={"band-chip band-" + band}>{band.toUpperCase()}</span>
        <span className="rcard-points">{points}/{maxPoints}</span>
      </div>

      {/* category breakdown */}
      <div className="cat-row">
        {Object.entries(card.category_points || {}).map(([cat, pts]) => {
          const min = (card.category_min || {})[cat];
          const ok = min == null || pts >= min;
          return (
            <span key={cat} className={"cat-pill" + (ok ? "" : " cat-fail")}>
              {cat.split(" ")[0]} {pts}/{min ?? "?"}
            </span>
          );
        })}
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

      {/* briefing + failed checkpoints (only when not green) */}
      {card.failed_checkpoints?.length > 0 && (
        <div className="briefing">
          {card.briefing?.summary && <p className="brief-summary">⚠ {card.briefing.summary}</p>}
          {card.briefing?.suggested_fix && <p className="brief-fix">💡 {card.briefing.suggested_fix}</p>}
          <details className="failed-cps">
            <summary>{card.failed_checkpoints.length} failed checkpoint(s)</summary>
            <ul>
              {card.failed_checkpoints.map((c) => (
                <li key={c.id}><code>{c.id}</code> {c.name} — {c.reason}</li>
              ))}
            </ul>
          </details>
        </div>
      )}

      {/* `improving` is checked FIRST so a reviewer can Improve again on an already-improved card
          (chaining from the current `view`, not the original) — Items 1 & 7. */}
      {improving ? (
        <ImproveBox original={view}
          onImprove={(fb) => onImprove(view, fb)}
          onConfirm={({ improved, feedback, score }) => {
            onDecide({ qid: q.qid, action: "improve", edited: improved, feedback_text: feedback, score });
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
      )}
    </div>
  );
}
