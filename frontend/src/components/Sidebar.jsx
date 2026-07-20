import { useState } from "react";
import { NavLink, useSearchParams } from "react-router-dom";
import { useWorkspace } from "../context/Workspace.jsx";
import { useAuth } from "../context/AuthContext.jsx";
import { withParams } from "../lib/navigation.js";
import Modal from "./Modal.jsx";
import UploadForm from "./UploadForm.jsx";
import CostBadge from "./CostBadge.jsx";

// The app's persistent left rail: brand, the ONE shared course→session picker, primary nav,
// and Upload. Every view reads the same selection from the Workspace context.
export default function Sidebar() {
  const {
    courses, course, setCourse, sessions, session, setSession,
    loadingSessions, error, retry, selectUploaded,
  } = useWorkspace();
  const { user, logout } = useAuth();
  const [searchParams] = useSearchParams();
  const [showUpload, setShowUpload] = useState(false);

  const navClass = ({ isActive }) => "nav-item" + (isActive ? " active" : "");

  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-mark">◆</div>
        <div>
          <div className="brand-name">Agentic MCQs Auto-Generation Workflow</div>
          <div className="brand-sub">AI quiz generator</div>
        </div>
      </div>

      <div className="sidebar-picker">
        <label className="field">
          <span className="field-label">Course</span>
          <select value={course} onChange={(e) => setCourse(e.target.value)}>
            <option value="">— select —</option>
            {courses.map((c) => <option key={c} value={c}>{c}</option>)}
          </select>
        </label>
        <label className="field">
          <span className="field-label">Session</span>
          <select value={session} onChange={(e) => setSession(e.target.value)}
            disabled={!course || loadingSessions}>
            <option value="">{loadingSessions ? "Loading…" : "— select —"}</option>
            {sessions.map((s) => <option key={s.session} value={s.session}>{s.session_title}</option>)}
          </select>
        </label>
        <button className="btn btn-ghost btn-sm upload-btn" onClick={() => setShowUpload(true)}>
          ⤓ Upload session
        </button>
        {error && (
          <div className="picker-error">
            <span>⚠ Couldn't load {sessions.length ? "courses" : "sessions"}.</span>
            <button className="btn btn-sm btn-primary" onClick={retry}>Retry</button>
          </div>
        )}
      </div>

      <nav className="sidebar-nav">
        <NavLink to={withParams("/", searchParams)} end className={navClass}>📖 Reading material</NavLink>
        <NavLink to={withParams("/generate", searchParams)} className={navClass}>✦ Generate quiz</NavLink>
        <NavLink to={withParams("/history", searchParams)} className={navClass}>🕘 History</NavLink>
        <NavLink to={withParams("/rubric", searchParams)} className={navClass}>▤ Rubric</NavLink>
        <NavLink to={withParams("/learned", searchParams)} className={navClass}>🧠 What it learned</NavLink>
      </nav>

      <div className="sidebar-foot">
        <CostBadge />
        {user && (
          <div className="sidebar-user">
            {user.picture
              ? <img className="avatar" src={user.picture} alt="" referrerPolicy="no-referrer" />
              : <div className="avatar avatar-fallback">{(user.name || user.email || "?")[0].toUpperCase()}</div>}
            <div className="user-meta">
              <div className="user-name" title={user.email}>{user.name || user.email}</div>
              <button className="btn btn-ghost btn-sm" onClick={logout}>Log out</button>
            </div>
          </div>
        )}
      </div>

      {showUpload && (
        <Modal title="Upload a session" onClose={() => setShowUpload(false)}>
          <UploadForm courses={courses} defaultCourse={course}
            onUploaded={(res) => { setShowUpload(false); selectUploaded(res); }} />
        </Modal>
      )}
    </aside>
  );
}
