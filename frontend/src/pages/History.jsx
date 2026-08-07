import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router";
import { api, MAX_RUNS } from "../lib/api.js";
import { useKeepSearch, withParams } from "../lib/navigation.js";
import Loading from "../components/Loading.jsx";
import Empty from "../components/Empty.jsx";
import ErrorState from "../components/ErrorState.jsx";

// Past generation runs (newest first). Run lifecycle (Feature 5.2):
//   running + live   → ⏵ Running (a driver thread is actually executing)
//   running + !live  → never shown (startup reconcile relabels orphans to 'stalled')
//   stalled          → ⏸ paused, costs nothing → [Resume] [Dismiss]
//   paused           → ⏸ Paused (reviewer stopped it, Feature 10) → [Resume] [Dismiss]
//   awaiting_human   → ⏳ Awaiting review → [Open]
//   done / error / dismissed → terminal
const TERMINAL = new Set(["done", "error", "dismissed"]);

function presentStatus(r) {
  if (r.status === "running") return r.live
    ? { cls: "live", icon: "⏵", label: "Running", note: "executing now" }
    : { cls: "stalled", icon: "⏸", label: "Stalled", note: "paused — costs nothing" };
  if (r.status === "stalled") return { cls: "stalled", icon: "⏸", label: "Stalled", note: "paused — costs nothing" };
  if (r.status === "paused") return { cls: "paused", icon: "⏸", label: "Paused", note: "you stopped it — costs nothing" };
  if (r.status === "awaiting_human") return { cls: "awaiting", icon: "⏳", label: "Awaiting review", note: "needs your input" };
  if (r.status === "done") return { cls: "done", icon: "✓", label: "Done", note: "" };
  if (r.status === "error") return { cls: "error", icon: "✗", label: "Error", note: "" };
  if (r.status === "dismissed") return { cls: "dismissed", icon: "—", label: "Dismissed", note: "" };
  return { cls: "unknown", icon: "•", label: r.status, note: "" };
}

export default function History() {
  const [runs, setRuns] = useState(null);
  const [error, setError] = useState(null);
  const [refreshing, setRefreshing] = useState(false);
  const navigate = useKeepSearch();
  const [searchParams] = useSearchParams();

  // `silent` = a background/auto refresh: keep showing the current list on a transient failure
  // (e.g. a momentary DB blip) instead of blanking to an error.
  const load = ({ silent = false } = {}) => {
    setRefreshing(true);
    return api.listRuns({ limit: MAX_RUNS })
      .then((d) => { setRuns(d.runs || []); setError(null); })
      .catch((e) => { if (!silent) setError(e); })
      .finally(() => setRefreshing(false));
  };
  useEffect(() => {
    load();
    const t = setInterval(() => load({ silent: true }), 15000);   // keep the list fresh without a reload
    return () => clearInterval(t);
  }, []);

  async function resume(runId) {
    try { await api.recoverRun(runId); } catch { /* opening the run will retry/auto-recover */ }
    navigate(`/run/${runId}`);
  }
  async function dismiss(runId) {
    try { await api.dismissRun(runId); } catch { /* ignore */ }
    load();
  }

  const fmt = (iso) => (iso ? new Date(iso).toLocaleString() : "—");
  const isStalled = (r) => r.status === "stalled" || r.status === "paused" || (r.status === "running" && !r.live);

  return (
    <div className="view">
      <header className="view-head view-head-row">
        <div>
          <h1 className="view-title">History{runs && runs.length ? ` · ${runs.length} run${runs.length === 1 ? "" : "s"}` : ""}</h1>
          <p className="view-sub">Past runs — open one to review its pipeline, or resume a paused run. Stalled runs are not executing and cost nothing.{runs && runs.length >= MAX_RUNS ? ` Showing the most recent ${MAX_RUNS}.` : ""}</p>
        </div>
        <button className="btn btn-sm btn-ghost" onClick={() => load()} disabled={refreshing}>
          {refreshing ? "Refreshing…" : "↻ Refresh"}
        </button>
      </header>

      {error && (
        <div className="card">
          <ErrorState error={error} />
          <button className="btn btn-sm btn-primary" style={{ marginTop: 8 }} onClick={() => { setError(null); load(); }}>
            Retry
          </button>
        </div>
      )}
      {!error && runs === null && <div className="card"><Loading label="Loading runs…" /></div>}
      {!error && runs && runs.length === 0 && (
        <div className="card"><Empty icon="🕘" label="No runs yet — generate a quiz to see it here." /></div>
      )}
      {!error && runs && runs.length > 0 && (
        <div className="card history-card">
          <table className="history-table">
            <thead>
              <tr><th>Started</th><th>Course</th><th>Session</th><th>Status</th><th></th></tr>
            </thead>
            <tbody>
              {runs.map((r) => {
                const s = presentStatus(r);
                const stop = (fn) => (e) => { e.stopPropagation(); fn(); };
                return (
                  // The whole row opens the run — robust even if the action column is off-screen.
                  <tr key={r.run_id} className="history-row" onClick={() => navigate(`/run/${r.run_id}`)}
                      title="Open this run">
                    <td className="muted">{fmt(r.started_at)}</td>
                    <td className="history-cell-wrap">{r.course}</td>
                    <td className="history-cell-wrap">{r.session}</td>
                    <td>
                      <span className={"run-status run-status-" + s.cls} title={s.note}>
                        <span className="run-status-icon">{s.icon}</span> {s.label}
                      </span>
                      {s.note && <span className="run-status-note muted"> · {s.note}</span>}
                    </td>
                    <td className="history-actions" onClick={(e) => e.stopPropagation()}>
                      {isStalled(r) && (
                        <>
                          <button className="btn btn-sm btn-primary" onClick={stop(() => resume(r.run_id))}>Resume ▸</button>
                          <button className="btn btn-sm btn-ghost" onClick={stop(() => dismiss(r.run_id))}>Dismiss</button>
                        </>
                      )}
                      {r.status === "awaiting_human" && (
                        <>
                          <button className="btn btn-sm btn-primary" onClick={stop(() => navigate(`/run/${r.run_id}`))}>Open ▸</button>
                          <button className="btn btn-sm btn-ghost" onClick={stop(() => dismiss(r.run_id))}>Dismiss</button>
                        </>
                      )}
                      {!isStalled(r) && r.status !== "awaiting_human" && (
                        <Link className="btn btn-sm" to={withParams(`/run/${r.run_id}`, searchParams)} onClick={(e) => e.stopPropagation()}>Open ▸</Link>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
