import QuestionCard from "./QuestionCard.jsx";
import Markdown from "./Markdown.jsx";

// One set's column: header (topics + planned outcomes), a collapsible reading-material panel
// (the exact source text this set's questions are grounded in), and the question cards.
export default function SetColumn({ title, set, gate, decisions, onDecide, onReset, onImprove }) {
  const questions = set?.questions || [];
  return (
    <div className="set-col card">
      <div className="set-head">
        <h2 className="section-title">{title}</h2>
        {set && (
          <span className="muted">
            {questions.length} questions{set.rounds ? ` · ${set.rounds} rounds` : ""}
          </span>
        )}
      </div>

      {/* Outcomes (from `plan`) once available, else the split's topic division (from `split`) so
          the set's contents are visible the moment the split lands — not only after generation. */}
      {set?.outcomes?.length > 0 ? (
        <div className="chips">
          {set.outcomes.map((o) => <span key={o} className="chip chip-soft">{o}</span>)}
        </div>
      ) : set?.topics?.length > 0 ? (
        <div className="chips">
          {set.topics.slice(0, 8).map((t) => <span key={t} className="chip chip-soft">{t}</span>)}
        </div>
      ) : null}

      {set?.text && (
        <details className="source-panel">
          <summary>📖 Reading material ({title}) — {set.text.length.toLocaleString()} chars</summary>
          <div className="source-body prose"><Markdown>{set.text}</Markdown></div>
        </details>
      )}

      {!set && <div className="muted">Working…</div>}
      {set && questions.length === 0 && (
        <div className="muted gen-placeholder">✍ Generating questions…</div>
      )}

      <div className="qlist">
        {questions.map((q) => (
          <QuestionCard key={q.qid} q={q} gate={gate}
            decision={decisions?.[q.qid]} onDecide={onDecide} onReset={onReset} onImprove={onImprove} />
        ))}
      </div>
    </div>
  );
}
