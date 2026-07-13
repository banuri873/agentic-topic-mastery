import { useState } from "react";

// Outcome-review gate (Feature F.2): edit/add/remove the planned outcomes (one per line) before
// generation, or ask the AI to re-plan for more/different ones. `data` = { outcomes:{scope:[...]},
// replanRound, maxReplan }. onConfirm({scope:[...]}) / onReplan({note, add, scopes}).
const LABELS = { pool: "Practice pool", module: "Module", set_a: "Set 1", set_b: "Set 2" };

export default function OutcomeGate({ data, onConfirm, onReplan, busy }) {
  const scopes = Object.keys(data.outcomes || {});
  const [text, setText] = useState(() => {
    const m = {};
    for (const s of scopes) m[s] = (data.outcomes[s] || []).join("\n");
    return m;
  });
  const [note, setNote] = useState("");
  const [add, setAdd] = useState(0);

  const lines = (s) => (text[s] || "").split("\n").map((x) => x.trim()).filter(Boolean);
  const parse = () => Object.fromEntries(scopes.map((s) => [s, lines(s)]));
  const canReplan = (data.replanRound || 0) < (data.maxReplan || 0);

  return (
    <div className="card outcome-gate">
      <h2 className="section-title">Review the learning outcomes</h2>
      <p className="muted">
        Each outcome becomes one question. Edit the text, add lines, or remove lines (one outcome per
        line). Confirm to generate — or ask the AI to re-plan for more / different outcomes.
      </p>
      {scopes.map((s) => (
        <label key={s} className="outcome-scope">
          <span className="field-label">{LABELS[s] || s} — {lines(s).length} outcomes</span>
          <textarea
            className="outcome-textarea"
            rows={Math.min(16, Math.max(5, (text[s] || "").split("\n").length + 1))}
            value={text[s]}
            onChange={(e) => setText({ ...text, [s]: e.target.value })}
          />
        </label>
      ))}
      <div className="outcome-actions">
        <button className="btn btn-primary" disabled={busy} onClick={() => onConfirm(parse())}>
          {busy ? "Submitting…" : "Confirm outcomes ▸"}
        </button>
      </div>
      <details className="outcome-replan">
        <summary>↻ Ask the AI to re-plan {canReplan ? "" : "(limit reached)"}</summary>
        <label className="field">
          <span className="field-label">What to change (optional)</span>
          <input value={note} onChange={(e) => setNote(e.target.value)}
            placeholder="e.g. cover deployment topics; more application-level outcomes" />
        </label>
        <label className="field">
          <span className="field-label">Add more outcomes</span>
          <select value={add} onChange={(e) => setAdd(Number(e.target.value))}>
            <option value={0}>keep the same count</option>
            {[5, 10, 15].map((n) => <option key={n} value={n}>+{n} more</option>)}
          </select>
        </label>
        <button className="btn" disabled={busy || !canReplan}
          onClick={() => onReplan({ note, add, scopes })}>
          ↻ Re-plan outcomes
        </button>
      </details>
    </div>
  );
}
