import { useEffect, useState } from "react";
import { api } from "../lib/api.js";
import Loading from "../components/Loading.jsx";
import ErrorState from "../components/ErrorState.jsx";

export default function RubricView() {
  const [rubric, setRubric] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    api.getRubric().then(setRubric).catch(setError);
  }, []);

  if (error) return <ErrorState error={error} />;
  if (!rubric) return <Loading label="Loading rubric…" />;

  const byCategory = {};
  for (const cp of rubric.checkpoints) {
    (byCategory[cp.category] ||= []).push(cp);
  }

  return (
    <div>
      <div className="page-head">
        <h1>Evaluation rubric</h1>
        <p>{rubric.checkpoints.length} checkpoints · binary, by category · read-only</p>
      </div>

      <div className="mins-grid">
        {Object.entries(rubric.category_min).map(([scope, cats]) => (
          <div key={scope} className="card mins-card">
            <h4>{scope.replace("_", " ")} · all required to pass</h4>
            {Object.entries(cats).map(([cat, min]) => (
              <div key={cat} className="mins-row">
                <span>{cat}</span>
                <b>{min}/{min}</b>
              </div>
            ))}
          </div>
        ))}
      </div>

      {Object.entries(byCategory).map(([category, items]) => (
        <section key={category} className="rubric-category">
          <h3>{category}</h3>
          {items.map((cp) => (
            <div key={cp.id} className="card checkpoint">
              <div className="cp-head">
                <span className="cp-id">{cp.id}</span>
                <span className="cp-name">{cp.name}</span>
                {cp.met_when && cp.met_when.includes(" Also:") && (
                  <span className="chip chip-learned" title="sharpened from recurring reviewer feedback">
                    🧠 learned from reviews
                  </span>
                )}
                <span className="chip chip-muted">{cp.scope.replace("_", " ")}</span>
              </div>
              <div className="cp-criterion">{cp.criterion}</div>
              <div className="cp-metwhen">
                <b>Met when:</b> {cp.met_when}
              </div>
              <div className="cp-examples">
                <div className="callout good">
                  <b>Good</b> — {cp.good_example}
                </div>
                <div className="callout bad">
                  <b>Bad</b> — {cp.bad_example}
                </div>
              </div>
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
