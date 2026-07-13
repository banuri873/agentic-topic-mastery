import Markdown from "./Markdown.jsx";

// A read-only question card shown WHILE the rubric is scoring (between accept and the rubric gate),
// so the questions never vanish. The band chip starts "⏳ evaluating…" and fills to its colour the
// moment this question's `critic` event arrives — same pending→verdict idiom as QuestionCard.
export default function ScoringCard({ q, score }) {
  const correct = (q.correct_option || "").split(",").map((s) => s.trim());
  const band = score?.band;
  const chip = band
    ? { cls: "band-chip band-" + band, text: `${band.toUpperCase()} · ${score.points}/${score.max_points || 25}` }
    : { cls: "band-chip band-pending", text: "⏳ evaluating…" };

  return (
    <div className={"qcard rcard" + (band ? " band-" + band : " scoring")}>
      <div className="qcard-head">
        <span className="chip">{q.covers_concept || q.learning_outcome}</span>
        <span className="spacer" />
        <span className={chip.cls}>{chip.text}</span>
      </div>
      <div className="q-text prose"><Markdown>{q.question_text}</Markdown></div>
      <ul className="q-options">
        {Object.entries(q.options || {}).map(([k, v]) => (
          <li key={k} className={correct.includes(k) ? "opt-correct" : ""}>
            <code>{k}</code> {v} {correct.includes(k) && <span className="opt-tick">✓</span>}
          </li>
        ))}
      </ul>
    </div>
  );
}
