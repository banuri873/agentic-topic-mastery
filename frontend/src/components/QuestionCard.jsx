import { useState } from "react";
import Markdown from "./Markdown.jsx";
import RejectBox from "./RejectBox.jsx";
import ImproveBox from "./ImproveBox.jsx";

// One generated MCQ. At the gate, shows Accept / Improve / Delete controls and reports the chosen
// decision back via onDecide({ qid, action, edited?, reason?, feedback_text? }). Improve (Feature 6)
// asks for feedback → the agent rewrites the question → on submit the feedback is distilled into
// memory. Delete requires a reason. Both teach the system.
export default function QuestionCard({ q, gate, decision, onDecide, onReset, onImprove }) {
  const [improving, setImproving] = useState(false);
  const [deleting, setDeleting] = useState(false);

  // Once the reviewer accepts an "improve" rewrite, show the rewritten content (not the original) so
  // the change is visible and stays visible. Pipeline fields (qid, check, eligibility) stay from `q`.
  const isImproved = decision?.action === "improve" && decision.edited;
  const view = isImproved ? { ...q, ...decision.edited } : q;

  const checked = !!q.check;                 // a concept-check verdict has arrived
  const eligible = q.eligible_for_rubric ?? q.check?.met;
  const correct = (view.correct_option || "").split(",").map((s) => s.trim());
  const hasCode = view.code && String(view.code).trim().toUpperCase() !== "NA";
  const optionless = !view.options || Object.keys(view.options).length === 0;
  const badge = !checked
    ? { cls: "badge", text: "⋯ checking" }
    : eligible
    ? { cls: "badge badge-ok", text: "✓ covered" }
    : { cls: "badge badge-warn", text: "needs attention" };

  return (
    <div className={"qcard" + (decision ? ` decided-${decision.action}` : "") + (checked ? "" : " qcard-pending")}>
      <div className="qcard-head">
        <span className="chip">{q.covers_concept || q.learning_outcome}</span>
        {isImproved && <span className="badge badge-ok">✎ improved</span>}
        <span className={badge.cls}>{badge.text}</span>
      </div>

      <div className="q-text"><Markdown>{view.question_text}</Markdown></div>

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
              <span className="opt-key">{k.replace("OPTION_", "")}</span> {v}
              {correct.includes(k) && <span className="opt-tick">✓</span>}
            </li>
          ))}
        </ul>
      )}
      {optionless && view.expected_output != null && view.expected_output !== "" && (
        <div className="q-output"><strong>Expected output:</strong> <code>{view.expected_output}</code></div>
      )}
      {view.explanation && <div className="q-expl"><strong>Why:</strong> {view.explanation}</div>}
      {checked && !q.check.met && q.check.reason && <div className="q-reason">⚠ {q.check.reason}</div>}

      {gate && (
        /* `improving` first → "Improve again" chains from the current `view`, not the original (Items 1 & 7). */
        improving ? (
          <ImproveBox original={view}
            onImprove={(fb) => onImprove(view, fb)}
            onConfirm={({ improved, feedback, score }) => {
              onDecide({ qid: q.qid, action: "improve", edited: improved, feedback_text: feedback, score });
              setImproving(false);
            }}
            onCancel={() => setImproving(false)}
          />
        ) : deleting ? (
          <RejectBox confirmLabel="Confirm delete"
            onConfirm={({ rejection_reasons, feedback_text }) => {
              const reason = [...rejection_reasons, feedback_text].filter(Boolean).join("; ");
              onDecide({ qid: q.qid, action: "drop", reason });
              setDeleting(false);
            }}
            onCancel={() => setDeleting(false)}
          />
        ) : decision ? (
          <div className="qcard-decided">
            <div className="qcard-actions">
              <span className={"decided-tag decided-" + decision.action}>
                {decision.action === "improve" ? "✓ accepted · improved"
                  : decision.action === "drop" ? "deleted" : "✓ accepted"}
              </span>
              {decision.action === "improve" && (
                <button className="btn btn-sm" onClick={() => setImproving(true)} disabled={!onImprove}>Improve again</button>
              )}
              {onReset && <button className="btn btn-sm btn-ghost" onClick={() => onReset(q.qid)}>Change ↺</button>}
            </div>
            {(decision.feedback_text || decision.reason) && (
              <div className="decided-note muted">
                {decision.action === "improve" ? "Improved" : "Reason"}: “{decision.feedback_text || decision.reason}”
              </div>
            )}
          </div>
        ) : (
          <div className="qcard-actions">
            <button className="btn btn-ok btn-sm" onClick={() => onDecide({ qid: q.qid, action: "accept" })}>Accept</button>
            <button className="btn btn-sm" onClick={() => setImproving(true)} disabled={!onImprove}>Improve</button>
            <button className="btn btn-danger btn-sm" onClick={() => setDeleting(true)}>Delete</button>
          </div>
        )
      )}
    </div>
  );
}
