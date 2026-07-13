export default function ErrorState({ error }) {
  const msg = error?.message || "Something went wrong.";
  return (
    <div className="state state-error">
      <div className="state-icon">⚠️</div>
      <div>
        {msg}
        {error?.status ? ` (${error.status})` : ""}
      </div>
    </div>
  );
}
