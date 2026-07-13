// A passive "the agent is working" note — muted, with a spinner, deliberately NOT styled like a
// button or a gate, so the user never mistakes automated progress for a required action.
export default function ProgressNote({ title, hint }) {
  return (
    <div className="progress-note">
      <span className="spinner" aria-hidden="true" />
      <div>
        <div className="progress-note-title">{title}</div>
        {hint && <div className="progress-note-hint">{hint}</div>}
      </div>
    </div>
  );
}
