// The ONE prominent "action needed" banner, shown only at a real human gate (generation / rubric /
// variants). Sticky + highlighted so it can never be confused with a passive progress note. Exactly
// one is visible at a time. `flagged` (optional) drives an "N need your decision" emphasis.
export default function GateBanner({ title, hint, cta, flagged = 0, busy, onSubmit }) {
  return (
    <div className="gate-banner">
      <div className="gate-banner-mark">✋</div>
      <div className="gate-banner-body">
        <div className="gate-banner-title">
          Action needed — {title}
          {flagged > 0 && <span className="gate-flag-pill">{flagged} need your decision</span>}
        </div>
        <div className="gate-banner-hint">{hint}</div>
      </div>
      <button className="btn btn-primary btn-lg" disabled={busy} onClick={onSubmit}>
        {busy ? "Submitting…" : cta}
      </button>
    </div>
  );
}
