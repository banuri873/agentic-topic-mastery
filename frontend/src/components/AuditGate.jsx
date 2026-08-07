import { useMemo, useState } from "react";
import Markdown from "./Markdown.jsx";

// Content-audit gate (Feature 12) — accuracy-first phase. Shows EVERY audited item with a currency
// judgment (Correct / Incorrect / Uncertain) as a two-column "deck": the CURRENT content on the left
// (rendered as markdown, or a formatted question), and WHY it's flagged (reason + entity verdicts +
// evidence + retrieval trace) on the right. The reviewer grades each Agree/Disagree per component
// (Disagree can add a reason + a corrected verdict), then either "Re-judge with my feedback" (the agent
// corrects + re-judges in-run) or "Confirm & finish".
//   data = { findings, summary, sourceAllowlist, round, maxRounds }
//   onSubmit({ action: "refine"|"finish", grades: { qid: {agree, reason?, corrected_status?} } })
const CHIP = {
  correct: { label: "Correct", cls: "chip-ok" },
  incorrect: { label: "Incorrect", cls: "chip-bad" },
  uncertain: { label: "Uncertain", cls: "chip-muted" },
};

function StatusChip({ status }) {
  const c = CHIP[status] || CHIP.uncertain;
  return <span className={"audit-chip " + c.cls}>{c.label}</span>;
}

function shortHost(url) {
  try { return new URL(url).hostname.replace(/^www\./, ""); } catch { return url; }
}

// Entity currency verdict → chip colour (green current / red deprecated / grey uncertain).
function verdictChip(verdict) {
  const v = (verdict || "").toLowerCase();
  if (v === "current") return "chip-ok";
  if (v === "deprecated") return "chip-bad";
  return "chip-muted";
}

const QUIZ_ARTIFACTS = ["classroom_quiz", "mcq_practice", "module_quiz"];

// Friendly, clearly-segregated section labels for each artifact group.
const ARTIFACT_META = {
  reading_material: "📖 Reading material",
  question_bank: "🧩 Objective questions (course catalog)",
  slides: "🖼 Slides",
  transcript: "🎬 Transcript",
  mcq_practice: "🎯 MCQ Practice",
  module_quiz: "📚 Module Quiz",
};
function artifactLabel(a) {
  if (ARTIFACT_META[a]) return ARTIFACT_META[a];
  // Catalog objective questions, segregated per unit: "question_bank::Classroom Quiz A" etc.
  if (String(a).startsWith("question_bank")) {
    const unit = a.includes("::") ? a.split("::")[1] : "Objective questions";
    const icon = /classroom/i.test(unit) ? "📝" : /mcq|practice/i.test(unit) ? "🎯"
      : /module/i.test(unit) ? "📚" : "🧩";
    return `${icon} ${unit}`;
  }
  if (String(a).startsWith("classroom_quiz")) {
    const set = a.includes("set_02") ? " · Set 2" : a.includes("set_01") ? " · Set 1" : "";
    return `📝 Classroom Quiz${set}`;
  }
  return a;
}

// A question `before` is a plain joined string built by the backend `_render_quiz_item` (audit.py):
// stem line(s), a "CODE:" block, "[*]"/"[ ]" option lines (* = correct), "OUTPUT:" and "EXPLANATION:".
// Parse those markers back into structured parts so we can render a proper question, not raw text.
function parseQuestion(before) {
  const lines = String(before || "").split("\n");
  const stem = [];
  const code = [];
  const options = [];
  let output = null, explanation = null, mode = "stem";
  for (const line of lines) {
    if (line === "CODE:") { mode = "code"; continue; }
    const opt = line.match(/^\[([* ])\]\s?(.*)$/);
    if (opt) { mode = "opt"; options.push({ correct: opt[1] === "*", text: opt[2] }); continue; }
    if (line.startsWith("OUTPUT:")) { output = line.slice(7).trim(); mode = "meta"; continue; }
    if (line.startsWith("EXPLANATION:")) { explanation = line.slice(12).trim(); mode = "meta"; continue; }
    if (mode === "code") { code.push(line); continue; }
    if (mode === "opt" && options.length) { options[options.length - 1].text += "\n" + line; continue; }
    if (mode === "stem") { stem.push(line); continue; }
  }
  return { stem: stem.join("\n").trim(), code: code.join("\n").trim(), options, output, explanation };
}

function QuestionView({ before }) {
  const q = useMemo(() => parseQuestion(before), [before]);
  const structured = q.options.length || q.code || q.output || q.explanation;
  if (!structured && !q.stem) return <pre className="audit-pre">{before}</pre>;
  return (
    <>
      {q.stem && <div className="q-text prose"><Markdown>{q.stem}</Markdown></div>}
      {q.code && <pre className="q-code"><code>{q.code}</code></pre>}
      {q.options.length > 0 && (
        <ul className="q-options">
          {q.options.map((o, i) => (
            <li key={i} className={o.correct ? "opt-correct" : ""}>
              {o.text} {o.correct && <span className="opt-tick">✓</span>}
            </li>
          ))}
        </ul>
      )}
      {q.output != null && q.output !== "" && (
        <div className="q-output"><strong>Expected output:</strong> <code>{q.output}</code></div>
      )}
      {q.explanation && <div className="q-expl"><strong>Why:</strong> {q.explanation}</div>}
    </>
  );
}

// The LEFT column body: the actual content being judged, formatted by kind.
function BeforeContent({ f }) {
  const before = f.before || "";
  if (!before) return <div className="muted audit-meta">(no content captured)</div>;
  if (f.kind === "question" || f.kind === "coding_question") return <QuestionView before={before} />;
  return <div className="q-text prose"><Markdown>{before}</Markdown></div>;
}

function JudgedItem({ f, grade, setGrade }) {
  const disagreeing = grade && grade.agree === false;
  const isCorrect = f.status === "correct";
  const entities = (f.entities || []).filter((e) => e.verdict);
  const suggestion = f.after || f.after_snippet || "";
  const hasSuggestion = !isCorrect && !!suggestion;
  return (
    <div className={"audit-item audit-card status-" + f.status}>
      <div className="audit-item-head">
        <strong>{f.title}</strong>
        <StatusChip status={f.status} />
        <span className="audit-kind muted">{f.kind}</span>
      </div>

      <div className="improve-diff">
        <div className="improve-col">
          <div className="improve-col-head">Current content</div>
          <BeforeContent f={f} />
        </div>
        <div className="improve-col improve-col-new audit-col-verdict">
          <div className="improve-col-head">{isCorrect ? "Verdict" : "Why it's flagged"}</div>
          {isCorrect
            ? <p className="audit-reason">✓ Verified up to date{f.reason ? ` — ${f.reason}` : ""}</p>
            : (f.reason && <p className="audit-reason">{f.reason}</p>)}
          {entities.length > 0 && (
            <div className="audit-section">
              <div className="audit-section-label">What changed</div>
              {entities.map((e, i) => (
                <div key={i} className="audit-entity">
                  <code>{e.entity}</code>
                  <span className={"audit-chip " + verdictChip(e.verdict)}>{e.verdict}</span>
                  {e.reason ? <span className="audit-entity-reason">{e.reason}</span> : null}
                </div>
              ))}
            </div>
          )}
          {!!(f.source_urls && f.source_urls.length) && (
            <div className="audit-section">
              <div className="audit-section-label">Sources</div>
              <div className="audit-links">
                {f.source_urls.map((u, i) => (
                  <a key={i} href={u} target="_blank" rel="noreferrer" className="audit-src-chip">[{i + 1}] {shortHost(u)}</a>
                ))}
              </div>
            </div>
          )}
          {!!(f.consulted && f.consulted.length) && (
            <details className="audit-retrieval">
              <summary>How we checked — {f.consulted.length} step(s)</summary>
              {f.consulted.map((c, i) => (
                <div key={i} className="audit-consulted">
                  {c.type === "search" ? (
                    <>
                      <div className="audit-consulted-q">🔎 <em>“{c.query}”</em></div>
                      {c.urls && c.urls.length ? (
                        <div className="audit-links">
                          {c.urls.map((u, j) => (
                            <a key={j} href={u} target="_blank" rel="noreferrer" className="audit-src-chip">{shortHost(u)}</a>
                          ))}
                        </div>
                      ) : <span className="muted">(no results)</span>}
                    </>
                  ) : (
                    <div className="audit-consulted-q">📄 <a href={c.url} target="_blank" rel="noreferrer" className="audit-src-chip">{shortHost(c.url)}</a></div>
                  )}
                </div>
              ))}
            </details>
          )}
          {hasSuggestion && grade?.agree !== true && (
            <div className="audit-suggested">
              <span className="muted">✎ A suggested fix is ready — click <b>Agree</b> to review &amp; apply it.</span>
            </div>
          )}
        </div>
      </div>

      <div className="audit-actions">
        <button className={"btn btn-sm" + (grade?.agree === true ? " btn-primary" : " btn-ghost")}
          onClick={() => setGrade(grade?.agree === true ? null : { agree: true, ...(hasSuggestion ? { apply: true } : {}) })}>
          {grade?.agree === true ? "👍 Agree" : "Agree"}
        </button>
        <button className={"btn btn-sm" + (disagreeing ? " btn-danger" : " btn-ghost")}
          onClick={() => setGrade(disagreeing ? null : { agree: false, reason: grade?.reason || "", corrected_status: grade?.corrected_status || "" })}>
          {disagreeing ? "👎 Disagree" : "Disagree"}
        </button>
      </div>
      {disagreeing && (
        <div className="audit-disagree">
          <label className="audit-meta">
            The correct verdict is:{" "}
            <select value={grade.corrected_status || ""}
              onChange={(e) => setGrade({ ...grade, corrected_status: e.target.value })}>
              <option value="">(unspecified)</option>
              <option value="correct">Correct</option>
              <option value="incorrect">Incorrect</option>
              <option value="uncertain">Uncertain</option>
            </select>
          </label>
          <textarea className="audit-edit" rows={2} placeholder="Why is the agent wrong? (teaches the agent for this run + future runs)"
            value={grade.reason || ""} onChange={(e) => setGrade({ ...grade, reason: e.target.value })} />
        </div>
      )}
      {grade?.agree === true && hasSuggestion && (
        <div className="audit-fix">
          <div className="audit-fix-head">
            <label>
              <input type="checkbox" checked={grade.apply !== false}
                onChange={(e) => setGrade({ ...grade, apply: e.target.checked })} />{" "}
              Apply this fix on <b>Confirm &amp; finish</b>
            </label>
            {f.fix_note && <span className="muted"> — {f.fix_note}</span>}
          </div>
          <textarea className="audit-fix-edit"
            rows={Math.min(16, Math.max(3, (grade.edited_after ?? suggestion).split("\n").length + 1))}
            value={grade.edited_after ?? suggestion}
            onChange={(e) => setGrade({ ...grade, edited_after: e.target.value })} />
          <div className="muted audit-meta">Edit the replacement above if needed — it's written to the source content on finish.</div>
        </div>
      )}
    </div>
  );
}

export default function AuditGate({ data, onSubmit, busy }) {
  const findings = data?.findings || [];
  const summary = data?.summary || {};
  const allowlist = data?.sourceAllowlist || [];
  const round = data?.round || 0;
  const maxRounds = data?.maxRounds || 0;
  const [grades, setGrades] = useState({});   // {qid: {agree, reason?, corrected_status?}}

  const groups = useMemo(() => {
    const g = {};
    for (const f of findings) (g[f.artifact] ||= []).push(f);
    return g;
  }, [findings]);

  const setGrade = (qid, g) =>
    setGrades((cur) => { const n = { ...cur }; if (g) n[qid] = g; else delete n[qid]; return n; });

  const gradedList = Object.values(grades);
  const agreed = gradedList.filter((g) => g.agree === true).length;
  const disagreed = gradedList.filter((g) => g.agree === false).length;
  const accuracy = gradedList.length ? Math.round((agreed / gradedList.length) * 100) : null;

  const submit = (action) => onSubmit({ action, grades });
  const agreeAll = () => {
    const n = {};
    for (const f of findings) n[f.qid] = { agree: true };
    setGrades(n);
  };

  return (
    <div className="card audit-gate">
      <h2 className="section-title">Content currency audit — review {round > 0 ? `(round ${round + 1})` : ""}</h2>
      <p className="muted">
        {summary.total || findings.length} items · {summary.correct || 0} correct · {summary.incorrect || 0} incorrect ·{" "}
        {summary.uncertain || 0} uncertain. Grade each judgment; disagree (with a reason) to teach the agent, then
        re-judge until you agree with everything.
      </p>
      <div className="audit-accuracy">
        <span className="muted">Your agreement this round:</span>{" "}
        <strong>{accuracy === null ? "—" : accuracy + "%"}</strong>{" "}
        <span className="muted">({agreed} agree · {disagreed} disagree · {findings.length - gradedList.length} ungraded)</span>
      </div>

      <p className="muted audit-scope">
        Audited: {Object.keys(groups).map((a) => `${a} (${groups[a].length})`).join(" · ") || "—"}.
        {!Object.keys(groups).some((a) => QUIZ_ARTIFACTS.includes(a) || a.startsWith("question_bank")) && (
          <> No generated quizzes for this session yet — generate a classroom / practice / module quiz
          first, then run the audit to review its questions.</>
        )}
      </p>

      {(() => {
        const sug = findings.filter((f) => f.status !== "correct" && (f.after || f.after_snippet));
        if (!sug.length) return null;
        const appr = sug.filter((f) => { const g = grades[f.qid]; return g?.agree === true && g.apply !== false; });
        return (
          <div className="audit-accuracy">
            <span className="muted">Suggested fixes:</span> <strong>{sug.length}</strong>{" "}
            <span className="muted">·</span> <strong>{appr.length}</strong>{" "}
            <span className="muted">approved to apply on finish</span>
          </div>
        );
      })()}

      {allowlist.length > 0 && (
        <details className="audit-sot">
          <summary>Source-of-truth documentation ({allowlist.length} preferred domains)</summary>
          <p className="muted">Official docs the investigator ranks first when checking currency. Per-item retrieval is under each finding.</p>
          <div className="audit-sot-list">
            {allowlist.map((d) => (
              <a key={d} className="audit-sot-chip" href={`https://${d}`} target="_blank" rel="noreferrer">{d}</a>
            ))}
          </div>
        </details>
      )}

      <div className="audit-actions">
        <button className="btn btn-sm btn-ghost" onClick={agreeAll} disabled={busy}>Agree with all</button>
        <button className="btn" disabled={busy || disagreed === 0 || round >= maxRounds}
          title={round >= maxRounds ? "Re-judge limit reached" : "Correct + re-judge the ones you disagreed with"}
          onClick={() => submit("refine")}>
          {busy ? "Re-judging…" : `↻ Re-judge ${disagreed} with my feedback`}
        </button>
        <button className="btn btn-primary" disabled={busy} onClick={() => submit("finish")}>
          {busy ? "Finishing…" : "Confirm & finish ▸"}
        </button>
      </div>

      {Object.entries(groups).map(([artifact, fs]) => {
        const nc = fs.filter((f) => f.status === "correct").length;
        const ni = fs.filter((f) => f.status === "incorrect").length;
        const nu = fs.filter((f) => f.status === "uncertain").length;
        const toReview = ni + nu;
        return (
          // Each content type is a collapsible section. Groups needing review open by default; the
          // all-correct ones stay collapsed so the page is short and easy to scan.
          <details key={artifact} className="audit-group" open={toReview > 0}>
            <summary className="audit-group-title">
              {artifactLabel(artifact)}
              <span className="muted"> — {fs.length} items ({nc} correct, {ni} incorrect, {nu} uncertain)</span>
              {toReview > 0 && <span className="audit-group-badge">{toReview} to review</span>}
            </summary>
            <div className="audit-group-body">
              {fs.map((f) => (
                <JudgedItem key={f.qid} f={f} grade={grades[f.qid]} setGrade={(g) => setGrade(f.qid, g)} />
              ))}
            </div>
          </details>
        );
      })}
    </div>
  );
}
