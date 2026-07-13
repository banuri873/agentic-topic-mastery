import Markdown from "./Markdown.jsx";
import VariantCard from "./VariantCard.jsx";

// One DEFAULT (base) question shown as a header card (text + options + correct answer), with its
// variants displayed beneath it. Used in both the live scoring view and the variants review gate.
//   base   — { key, question_text, concept, set_label, options?, correct_option? }
//   items  — [{ q, vtypeLabel, score, card }]  (card present only at the gate)
//   onDecide / decisions — gate only
export default function BaseVariantGroup({ base, items, decisions, onDecide, onReset, onImprove }) {
  const count = items.length;
  const correct = (base.correct_option || "").split(",").map((s) => s.trim());
  return (
    <div className="base-group">
      <div className="base-head">
        <span className="chip chip-base">Base · {base.concept || base.key}</span>
        <span className="spacer" />
        <span className="muted">{count ? `${count} variant${count === 1 ? "" : "s"}` : "generating variants…"}</span>
      </div>
      {base.question_text && (
        <div className="base-q prose"><Markdown>{base.question_text}</Markdown></div>
      )}
      {base.options && Object.keys(base.options).length > 0 && (
        <ul className="q-options base-options">
          {Object.entries(base.options).map(([k, v]) => (
            <li key={k} className={correct.includes(k) ? "opt-correct" : ""}>
              <code>{k}</code> {v} {correct.includes(k) && <span className="opt-tick">✓</span>}
            </li>
          ))}
        </ul>
      )}

      <div className="variant-divider"><span>variants</span></div>
      <div className="variant-list">
        {count === 0 ? (
          <div className="muted gen-placeholder">✍ Generating variants…</div>
        ) : (
          items.map(({ q, vtypeLabel, score, card }) => (
            <VariantCard
              key={q.qid}
              q={q}
              vtypeLabel={vtypeLabel}
              score={score}
              card={card}
              decision={decisions ? decisions[q.qid] : undefined}
              onDecide={onDecide}
              onReset={onReset}
              onImprove={onImprove}
            />
          ))
        )}
      </div>
    </div>
  );
}
