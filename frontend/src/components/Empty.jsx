export default function Empty({ icon = "📄", label = "Nothing here yet." }) {
  return (
    <div className="state">
      <div className="state-icon">{icon}</div>
      <div>{label}</div>
    </div>
  );
}
