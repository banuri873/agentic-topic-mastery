import { useState } from "react";

// Optional split gate (Feature C): assign each section to Set 1 or Set 2 before generation.
// `data` = { sections:[{idx, heading, tokens}], set_a:[idx], set_b:[idx] }.
// onConfirm({ set_a:[idx], set_b:[idx] }).
export default function SplitGate({ data, onConfirm, busy }) {
  const [assign, setAssign] = useState(() => {
    const m = {};
    for (const s of data.sections) m[s.idx] = (data.set_b || []).includes(s.idx) ? "set_b" : "set_a";
    return m;
  });
  const set = (idx, v) => setAssign((cur) => ({ ...cur, [idx]: v }));
  const counts = { set_a: 0, set_b: 0 };
  for (const s of data.sections) counts[assign[s.idx]] = (counts[assign[s.idx]] || 0) + 1;
  const valid = counts.set_a > 0 && counts.set_b > 0;

  const submit = () => {
    const a = [], b = [];
    for (const s of data.sections) (assign[s.idx] === "set_b" ? b : a).push(s.idx);
    onConfirm({ set_a: a, set_b: b });
  };

  return (
    <div className="card split-gate">
      <h2 className="section-title">Customize the set split</h2>
      <p className="muted">
        Assign each section to Set 1 or Set 2. Every section is used exactly once — Set 1: {counts.set_a} ·
        Set 2: {counts.set_b}.
      </p>
      <ul className="split-sections">
        {data.sections.map((s) => (
          <li key={s.idx} className="split-row">
            <span className="split-heading">{s.heading || `(section ${s.idx})`}</span>
            <div className="split-toggle" role="group">
              <button type="button" className={"btn btn-sm " + (assign[s.idx] === "set_a" ? "btn-primary" : "btn-ghost")}
                onClick={() => set(s.idx, "set_a")}>Set 1</button>
              <button type="button" className={"btn btn-sm " + (assign[s.idx] === "set_b" ? "btn-primary" : "btn-ghost")}
                onClick={() => set(s.idx, "set_b")}>Set 2</button>
            </div>
          </li>
        ))}
      </ul>
      <button className="btn btn-primary" disabled={busy || !valid} onClick={submit}>
        {busy ? "Submitting…" : "Confirm split ▸"}
      </button>
      {!valid && <p className="form-msg error">Each set needs at least one section.</p>}
    </div>
  );
}
