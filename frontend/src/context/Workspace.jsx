import { createContext, useContext, useEffect, useState, useCallback } from "react";
import { useSearchParams } from "react-router-dom";
import { api } from "../lib/api.js";

// The single source of truth for the selected course → session, shared across every view.
// Selection lives in the URL query string (?course=..&session=..) so it is reload-proof and
// shareable — no browser storage. Durable artifacts (runs, quizzes, feedback) live in Postgres.
const WorkspaceContext = createContext(null);

export function WorkspaceProvider({ children }) {
  const [searchParams, setSearchParams] = useSearchParams();
  const course = searchParams.get("course") || "";
  const session = searchParams.get("session") || "";

  const [courses, setCourses] = useState([]);
  const [sessions, setSessions] = useState([]);
  const [loadingSessions, setLoadingSessions] = useState(false);
  const [error, setError] = useState(null);

  const loadCourses = useCallback(() => {
    return api.getCourses()
      .then((d) => { setCourses(d.courses || []); setError(null); })
      .catch(setError);
  }, []);
  useEffect(() => { loadCourses(); }, [loadCourses]);

  // A stale/deleted course in the URL (e.g. an old bookmark) would fire a doomed sessions fetch and
  // surface an unclearable error — once courses are known, drop the param if it isn't among them.
  useEffect(() => {
    if (course && courses.length > 0 && !courses.includes(course)) {
      const next = new URLSearchParams(searchParams);
      next.delete("course"); next.delete("session");
      setSearchParams(next, { replace: true });
      setError(null);   // drop any error the doomed loadSessions(staleCourse) just set
    }
  }, [course, courses, searchParams, setSearchParams]);

  const loadSessions = useCallback((c) => {
    if (!c) { setSessions([]); return Promise.resolve(); }
    setLoadingSessions(true);
    return api.getSessions(c)
      .then((d) => { setSessions(d.sessions || []); setError(null); })
      .catch(setError)
      .finally(() => setLoadingSessions(false));
  }, []);

  // Keep the session list in sync with whatever course the URL holds (incl. on reload/deep-link).
  useEffect(() => { loadSessions(course); }, [course, loadSessions]);

  // One-click recovery if a courses/sessions fetch failed (e.g. a transient DB blip).
  const retry = useCallback(() => {
    setError(null);
    return loadCourses().then(() => loadSessions(course));
  }, [loadCourses, loadSessions, course]);

  const setCourse = useCallback((c) => {
    const next = new URLSearchParams(searchParams);
    if (c) next.set("course", c); else next.delete("course");
    next.delete("session");                       // course change clears the session
    setSearchParams(next, { replace: true });
  }, [searchParams, setSearchParams]);

  const setSession = useCallback((s) => {
    const next = new URLSearchParams(searchParams);
    if (s) next.set("session", s); else next.delete("session");
    setSearchParams(next, { replace: true });
  }, [searchParams, setSearchParams]);

  // After an upload: register the new course/session and select both in one URL update.
  const selectUploaded = useCallback(async (res) => {
    setCourses((cs) => (cs.includes(res.course) ? cs : [...cs, res.course].sort()));
    const next = new URLSearchParams(searchParams);
    next.set("course", res.course); next.set("session", res.session);
    setSearchParams(next, { replace: true });
    await loadSessions(res.course);
  }, [searchParams, setSearchParams, loadSessions]);

  const value = {
    courses, course, setCourse, sessions, session, setSession,
    loadingSessions, error, retry, selectUploaded,
  };
  return <WorkspaceContext.Provider value={value}>{children}</WorkspaceContext.Provider>;
}

export function useWorkspace() {
  const ctx = useContext(WorkspaceContext);
  if (!ctx) throw new Error("useWorkspace must be used within WorkspaceProvider");
  return ctx;
}
