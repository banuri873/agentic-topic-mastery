import { useEffect, useState } from "react";
import { api } from "../lib/api.js";
import Loading from "../components/Loading.jsx";
import ErrorState from "../components/ErrorState.jsx";
import Empty from "../components/Empty.jsx";

// Read-only transparency view: the generic authoring "lessons" the agent has learned from
// reviewer feedback, grouped by rubric category. Mirrors RubricView. Each rule shows how many
// times it was reinforced (hit_count) and the different phrasings it absorbed (aliases) — so the
// non-destructive, evolve-in-place learning is visible rather than hidden in the database.
export default function FeedbackRulesView() {
  const [rules, setRules] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    api.getFeedbackRules().then((d) => setRules(d.feedback_rules || [])).catch(setError);
  }, []);

  if (error) return <ErrorState error={error} />;
  if (!rules) return <Loading label="Loading what the system learned…" />;

  const byCategory = {};
  for (const r of rules) {
    (byCategory[r.category || "General authoring"] ||= []).push(r);
  }

  return (
    <div>
      <div className="page-head">
        <h1>What the system learned</h1>
        <p>
          {rules.length} reusable lesson{rules.length === 1 ? "" : "s"} distilled from reviewer
          feedback · grouped by category · read-only
        </p>
      </div>

      {!rules.length && (
        <div className="card">
          <Empty icon="🧠" label="No feedback learned yet — reject or improve a question to teach the system." />
        </div>
      )}

      {Object.entries(byCategory).map(([category, items]) => (
        <section key={category} className="rubric-category">
          <h3>{category}</h3>
          {items.map((r, i) => (
            <div key={r.checkpoint_ref + r.rule + i} className="card checkpoint">
              <div className="cp-head">
                <span className="badge" title="times this lesson was reinforced">
                  ↑ {r.hit_count} {r.hit_count === 1 ? "hit" : "hits"}
                </span>
                {r.source && <span className="chip chip-muted">{r.source.replace(/_/g, " ")}</span>}
                {r.checkpoint_ref && <span className="chip chip-muted">checkpoint {r.checkpoint_ref}</span>}
              </div>
              <div className="rule-text">{r.rule}</div>
              {r.aliases && r.aliases.length > 0 && (
                <details className="rule-aliases">
                  <summary>also phrased {r.aliases.length} other way{r.aliases.length === 1 ? "" : "s"}</summary>
                  <ul>
                    {r.aliases.map((a, j) => <li key={j}>{a}</li>)}
                  </ul>
                </details>
              )}
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
