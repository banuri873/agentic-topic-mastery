import { useCallback, useEffect, useState } from "react";
import { useWorkspace } from "../context/Workspace.jsx";
import { api } from "../lib/api.js";
import Loading from "../components/Loading.jsx";
import Empty from "../components/Empty.jsx";
import ErrorState from "../components/ErrorState.jsx";
import Article from "../components/Article.jsx";
import Modal from "../components/Modal.jsx";
import UploadForm from "../components/UploadForm.jsx";

// Reading view: shows the selected session's material. The course/session picker lives in the
// sidebar (shared via useWorkspace) — this page just renders what's selected, plus an
// "Update material" action that replaces the existing session's content (clean re-upload).
export default function ContentLibrary() {
  const { course, session, courses } = useWorkspace();
  const [doc, setDoc] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);
  const [editing, setEditing] = useState(false);

  const load = useCallback(() => {
    if (!course || !session) { setDoc(null); return; }
    setLoading(true); setError(null);
    api.getSession(course, session).then(setDoc).catch(setError).finally(() => setLoading(false));
  }, [course, session]);

  useEffect(() => { load(); }, [load]);

  return (
    <div className="view">
      <header className="view-head">
        <h1 className="view-title">Reading material</h1>
        <p className="view-sub">Browse a session’s source content — the same text the generator is grounded in.</p>
      </header>

      {error && <div className="card"><ErrorState error={error} /></div>}
      {!error && loading && <div className="card"><Loading label="Loading reading material…" /></div>}
      {!error && !loading && !session && (
        <div className="card"><Empty icon="📚" label="Pick a course and session in the sidebar to read its material." /></div>
      )}
      {!error && !loading && session && doc && (
        <Article course={course} doc={doc} onEdit={() => setEditing(true)} />
      )}

      {editing && doc && (
        <Modal title="Update reading material" onClose={() => setEditing(false)}>
          <UploadForm
            courses={courses}
            update={{ course, session, title: doc.session_title, text: doc.text }}
            onUploaded={() => { setEditing(false); load(); }}
          />
        </Modal>
      )}
    </div>
  );
}
