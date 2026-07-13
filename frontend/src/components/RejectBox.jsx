import { useState } from "react";

// Shared reason-capture for every reject/delete (Feature 5.4). The system self-evolves from these
// reasons (distilled into generic feedback rules + checkpoint promotions), so a reason is REQUIRED:
// Confirm stays disabled until at least one chip is picked or a note is typed. Used by QuestionCard
// (generation Delete), RubricCard + VariantCard (Reject).
//   onConfirm({ rejection_reasons: string[], feedback_text: string })  ·  onCancel()
const DEFAULT_REASONS = ["factual error", "ambiguous", "weak distractor", "off topic", "low value", "duplicate", "wrong format"];

export default function RejectBox({ reasons = DEFAULT_REASONS, confirmLabel = "Confirm reject", onConfirm, onCancel }) {
  const [picked, setPicked] = useState([]);
  const [note, setNote] = useState("");
  const canConfirm = picked.length > 0 || note.trim().length > 0;

  const toggle = (r) => setPicked((cur) => (cur.includes(r) ? cur.filter((x) => x !== r) : [...cur, r]));

  return (
    <div className="reject-box">
      <div className="reject-box-label">Why? <span className="muted">(required — the system learns from this)</span></div>
      <div className="reason-chips">
        {reasons.map((r) => (
          <button key={r} type="button"
            className={"reason-chip" + (picked.includes(r) ? " on" : "")}
            onClick={() => toggle(r)}>{r}</button>
        ))}
      </div>
      <input className="reject-note" placeholder="optional note…" value={note}
        onChange={(e) => setNote(e.target.value)} />
      <div className="reject-actions">
        <button className="btn btn-sm btn-danger" disabled={!canConfirm}
          title={canConfirm ? "" : "Pick a reason or add a note first"}
          onClick={() => onConfirm({ rejection_reasons: picked, feedback_text: note.trim() })}>
          {confirmLabel}
        </button>
        <button className="btn btn-sm" onClick={onCancel}>Cancel</button>
      </div>
    </div>
  );
}
