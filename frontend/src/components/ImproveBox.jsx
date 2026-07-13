import { useState } from "react";
import Markdown from "./Markdown.jsx";

// Feature 6 — replaces the manual "Edit" at every gate. The reviewer types feedback; the agent
// rewrites the question (preview), shown Original vs Improved side-by-side. On "Use this", the
// accepted rewrite + the feedback flow into the gate decision; on submit the backend distills the
// feedback into memory so the system self-evolves.
//   props: original (question), onImprove(feedback) → Promise<improvedQuestion>,
//          onConfirm({ improved, feedback }), onCancel()
export default function ImproveBox({ original, onImprove, onConfirm, onCancel }) {
  const [feedback, setFeedback] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [improved, setImproved] = useState(null);
  const [score, setScore] = useState(null);   // post-improve re-score (rubric/variants gates) — Item 4

  async function runImprove() {
    setBusy(true);
    setError("");
    try {
      // onImprove may resolve to the question directly (generation gate) or { improved, score }.
      const res = await onImprove(feedback.trim());
      setImproved(res?.improved ?? res);
      setScore(res?.score ?? null);
    } catch (e) {
      setError(e?.message || "Couldn't improve — try rephrasing your feedback.");
    } finally {
      setBusy(false);
    }
  }

  const correctOf = (q) => (q?.correct_option || "").split(",").map((s) => s.trim());
  const optList = (q) => (
    <ul className="q-options">
      {Object.entries(q?.options || {}).map(([k, v]) => (
        <li key={k} className={correctOf(q).includes(k) ? "opt-correct" : ""}>
          <code>{k}</code> {v} {correctOf(q).includes(k) && <span className="opt-tick">✓</span>}
        </li>
      ))}
    </ul>
  );
  // Feature 7: a code question carries its snippet in `code` (+ `code_language`); option-less code
  // types (CODE_ANALYSIS_TEXTUAL / FIB_CODING) carry the answer in `expected_output`. Show both sides
  // so the reviewer can see the improved code, not just the stem/options.
  const hasCode = (q) => q?.code && String(q.code).trim().toUpperCase() !== "NA";
  const optionless = (q) => !q?.options || Object.keys(q.options).length === 0;
  const codeBlock = (q) => hasCode(q) && (
    <>
      <pre className="q-code"><code>{q.code}</code></pre>
      {q.code_language && q.code_language !== "NA" && <div className="q-codelang muted">{q.code_language}</div>}
    </>
  );
  const outputBlock = (q) => optionless(q) && q?.expected_output != null && q.expected_output !== "" && (
    <div className="q-output"><strong>Expected output:</strong> <code>{q.expected_output}</code></div>
  );

  if (improved) {
    return (
      <div className="improve-box">
        <div className="improve-label">Review the rewrite — use it, or try again.</div>
        <div className="improve-diff">
          <div className="improve-col">
            <div className="improve-col-head">Original</div>
            <div className="q-text prose"><Markdown>{original.question_text}</Markdown></div>
            {codeBlock(original)}
            {optList(original)}
            {outputBlock(original)}
          </div>
          <div className="improve-col improve-col-new">
            <div className="improve-col-head">
              Improved
              {score?.band && (
                <span className={"band-chip band-" + score.band}>
                  {score.band.toUpperCase()}{score.points != null ? ` · ${score.points}/${score.max_points}` : ""}
                </span>
              )}
            </div>
            <div className="q-text prose"><Markdown>{improved.question_text}</Markdown></div>
            {codeBlock(improved)}
            {optList(improved)}
            {outputBlock(improved)}
            {improved.explanation && <div className="q-expl"><strong>Why:</strong> {improved.explanation}</div>}
          </div>
        </div>
        <div className="improve-actions">
          <button className="btn btn-sm btn-ok"
            onClick={() => onConfirm({ improved, feedback: feedback.trim(), score })}>Accept ✓</button>
          <button className="btn btn-sm" onClick={() => { setImproved(null); setScore(null); }}>Try again</button>
          <button className="btn btn-sm" onClick={onCancel}>Discard</button>
        </div>
      </div>
    );
  }

  return (
    <div className="improve-box">
      <div className="improve-label">
        Improve this question{" "}
        <span className="muted">— describe what to change; the agent rewrites it and learns from your feedback.</span>
      </div>
      <textarea className="improve-input" rows={3} value={feedback} autoFocus
        placeholder="e.g. make the distractors more plausible; tie the stem to the reading…"
        onChange={(e) => setFeedback(e.target.value)} />
      {error && <div className="improve-error">⚠ {error}</div>}
      <div className="improve-actions">
        <button className="btn btn-sm btn-primary" disabled={busy || !feedback.trim()} onClick={runImprove}>
          {busy ? "Improving…" : "Improve ▸"}
        </button>
        <button className="btn btn-sm" onClick={onCancel} disabled={busy}>Cancel</button>
      </div>
    </div>
  );
}
