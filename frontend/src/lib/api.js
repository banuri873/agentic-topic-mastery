// Last-resort USD→INR rate used only if the API response omits `usd_to_inr` (the backend normally
// supplies a live rate). Single source of truth — don't hardcode this number in components.
export const FALLBACK_USD_INR = 83.5;

// Max runs the History page fetches and displays. Mirrors the backend cap (MAX_RUNS_LIMIT in
// backend/api/agent.py, which clamps to this) — the truncation notice is derived from it, so both
// the fetch and the "showing the most recent N" message stay consistent from this one number.
export const MAX_RUNS = 500;

// One function per route. Relative /api → Vite proxy → FastAPI :5001.
async function j(res, { silent = false } = {}) {
  // SSO: an unauthenticated API call routes the browser to the in-app /login screen (which offers
  // "Sign in with Google"). Same-origin (dev proxy / prod nginx) means the session cookie flows
  // automatically, so no per-fetch credentials needed. `silent` skips the redirect for the auth
  // probe (getMe) so it can report "not logged in" without bouncing.
  if (res.status === 401 && !silent && typeof window !== "undefined") {
    if (window.location.pathname !== "/login") window.location.href = "/login";
  }
  if (res.ok) return res.json();
  let body = {};
  try {
    body = await res.json();
  } catch {
    /* non-JSON error */
  }
  throw Object.assign(new Error(body.error || res.statusText), {
    code: body.code,
    status: res.status,
  });
}

export const api = {
  // ── Auth (SSO) ──
  // Current signed-in user, or null if not logged in. Silent: a 401 here must NOT redirect (the
  // AuthContext uses it to decide login state on load).
  getMe: () => fetch("/api/auth/me").then((r) => j(r, { silent: true })),
  logout: () => fetch("/api/auth/logout", { method: "POST" }).then(j),

  getCourses: () => fetch("/api/content/courses").then(j),
  getSessions: (course) =>
    fetch(`/api/content/sessions?course=${encodeURIComponent(course)}`).then(j),
  getSession: (course, session) =>
    fetch(
      `/api/content/session?course=${encodeURIComponent(course)}&session=${encodeURIComponent(session)}`
    ).then(j),
  uploadSession: (formData) =>
    fetch("/api/content/upload", { method: "POST", body: formData }).then(j),
  getRubric: () => fetch("/api/rubric").then(j),
  // What the system has learned from reviewer feedback → {feedback_rules: [...]} (transparency view).
  getFeedbackRules: () => fetch("/api/feedback-rules").then(j),

  // ── Agent (Feature 3) ──
  // workflow: "classroom_quiz" (default) | "mcq_practice" (Feature 8). `targetCount` (Feature F,
  // multiple of 5; 0 = agent decides) sets the per-set (classroom) / total-pool (practice) size.
  // `customSplit` (Feature C, classroom only) opens the editable split gate.
  startRun: (course, session, workflow = "classroom_quiz", targetCount = 0, customSplit = false, forceRefresh = false) =>
    fetch("/api/agent/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ course, session, workflow, target_outcome_count: targetCount,
                             custom_split: customSplit, force_refresh: forceRefresh }),
    }).then(j),
  // Module Quiz (Feature 9): merge several selected sessions; `moduleName` is the run/export identity.
  // `targetCount` (Feature F) sets the per-session question floor.
  startModuleQuiz: (course, sessions, moduleName, targetCount = 0) =>
    fetch("/api/agent/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ course, sessions, module_name: moduleName, workflow: "module_quiz",
                             target_outcome_count: targetCount }),
    }).then(j),
  // Mock Interview (Feature 11): merge several sessions of a topic, harvest REAL interview questions;
  // `topicName` is the run/export identity.
  startMockInterview: (course, sessions, topicName) =>
    fetch("/api/agent/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ course, sessions, topic_name: topicName, workflow: "mock_interview" }),
    }).then(j),
  getRun: (runId) => fetch(`/api/agent/run/${runId}`).then(j),
  // Has this (course, session, workflow) already been generated? → {exists, run_id?, finished_at?, zips} (Feature 6).
  checkExists: (course, session, workflow = "classroom_quiz") =>
    fetch(`/api/agent/exists?course=${encodeURIComponent(course)}&session=${encodeURIComponent(session)}&workflow=${encodeURIComponent(workflow)}`).then(j),
  listRuns: ({ course, session, limit } = {}) => {
    const p = new URLSearchParams();
    if (course) p.set("course", course);
    if (session) p.set("session", session);
    if (limit) p.set("limit", limit);
    const qs = p.toString();
    return fetch(`/api/agent/runs${qs ? "?" + qs : ""}`).then(j);
  },
  resumeRun: (runId, decisions) =>
    fetch(`/api/agent/resume/${runId}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ decisions }),
    }).then(j),
  // Preview an LLM rewrite of one question from reviewer feedback (Feature 6). Returns { improved }.
  improveQuestion: (runId, { question, feedback, gate }) =>
    fetch(`/api/agent/improve/${runId}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, feedback, gate }),
    }).then(j),
  // Direct URL to download a finished run's portal zip for a set (Feature 6).
  downloadUrl: (runId, set) => `/api/agent/download/${runId}?set=${encodeURIComponent(set)}`,
  // Re-drive a stalled run from its last LangGraph checkpoint (Feature 4.1).
  recoverRun: (runId) => fetch(`/api/agent/recover/${runId}`, { method: "POST" }).then(j),
  // Mark a stalled run terminal so it leaves the active list (Feature 5.2).
  dismissRun: (runId) => fetch(`/api/agent/dismiss/${runId}`, { method: "POST" }).then(j),
  // Stop a live run at the next node boundary → status=paused, resumable via recoverRun (Feature 10).
  pauseRun: (runId) => fetch(`/api/agent/pause/${runId}`, { method: "POST" }).then(j),
  // Stop + abandon a run → dismissed (Feature 10); accepts a live run (unlike dismissRun).
  cancelRun: (runId) => fetch(`/api/agent/cancel/${runId}`, { method: "POST" }).then(j),
  // Live OpenRouter balance/usage for the header badge (server-side key; Feature 5.2).
  getCost: () => fetch("/api/agent/cost").then(j),
  // Live progress over Server-Sent Events. Returns the EventSource so the caller can close it.
  // `onOpen` fires on every (re)connection. The server replays the FULL event history on each
  // connect, so the caller resets its raw-event buffer there to avoid duplicating the history on a
  // reconnect (which otherwise grows the buffer without bound — see useAgentRun).
  streamRun: (runId, onEvent, onOpen) => {
    const es = new EventSource(`/api/agent/stream/${runId}`);
    if (onOpen) es.onopen = onOpen;
    es.onmessage = (e) => {
      try {
        onEvent(JSON.parse(e.data));
      } catch {
        /* keepalive / non-JSON */
      }
    };
    return es;
  },
};
