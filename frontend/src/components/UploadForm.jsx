import { useState } from "react";
import { api } from "../lib/api.js";

// Upload a session as a .md file or pasted text.
//  - Create mode (default): a NEW session, stored without embeddings — instant, viewable immediately.
//  - Update mode (pass `update={{course, session, title, text}}`): REPLACE an existing session's
//    material. Course/session are locked, the current text is pre-filled, and the submit sends
//    `replace=true` so the backend clears the old chunks and re-embeds the new ones.
export default function UploadForm({ courses, defaultCourse, onUploaded, update = null }) {
  const isUpdate = !!update;
  const [course, setCourse] = useState(update?.course || defaultCourse || "");
  const [sessionName, setSessionName] = useState(update?.session || "");
  const [file, setFile] = useState(null);
  const [text, setText] = useState(update?.text || "");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState(null);

  async function submit(e) {
    e.preventDefault();
    setMsg(null);
    if (!course.trim()) return setMsg({ kind: "error", text: "Course is required." });
    if (!file && !text.trim())
      return setMsg({ kind: "error", text: "Provide a .md file or paste text." });

    const form = new FormData();
    form.append("course", course.trim());
    if (sessionName.trim()) form.append("session", sessionName.trim());
    if (file) form.append("file", file);
    else form.append("text", text);
    if (isUpdate) {
      form.append("replace", "true");
      if (update.title) form.append("session_title", update.title);
    }

    setBusy(true);
    try {
      const res = await api.uploadSession(form);
      onUploaded?.(res); // parent refreshes the list / reloads the doc, and closes the modal
    } catch (err) {
      setMsg({ kind: "error", text: err.message || (isUpdate ? "Update failed." : "Upload failed.") });
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="form-grid" onSubmit={submit}>
      <p className="hint">
        {isUpdate
          ? "Replaces this session’s material — old chunks are cleared and the new text is re-embedded (searchable immediately)."
          : "Stored without embeddings — viewable immediately."}
      </p>
      <label>
        Course
        <input
          list="course-options"
          value={course}
          onChange={(e) => setCourse(e.target.value)}
          placeholder="select existing or type new"
          disabled={isUpdate}
        />
        <datalist id="course-options">
          {courses.map((c) => (
            <option key={c} value={c} />
          ))}
        </datalist>
      </label>
      <label>
        Session name
        <input
          value={sessionName}
          onChange={(e) => setSessionName(e.target.value)}
          placeholder="optional — derived from file / title if blank"
          disabled={isUpdate}
        />
      </label>
      <label>
        File (.md)
        <input
          type="file"
          accept=".md,text/markdown,text/plain"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
        />
      </label>
      <div className="divider-or">— or paste Markdown —</div>
      <label>
        Content
        <textarea
          rows={isUpdate ? 12 : 7}
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder={"# Title\n\nYour content…"}
        />
      </label>
      <button type="submit" className="btn btn-primary" disabled={busy}>
        {busy ? (isUpdate ? "Replacing…" : "Uploading…") : isUpdate ? "Replace material" : "Upload session"}
      </button>
      {msg && <div className={`form-msg ${msg.kind}`}>{msg.text}</div>}
    </form>
  );
}
