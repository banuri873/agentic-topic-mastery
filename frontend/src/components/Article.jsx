import Markdown from "./Markdown.jsx";

export default function Article({ course, doc, onEdit }) {
  return (
    <article className="card article">
      <div className="article-header">
        <div className="breadcrumb">
          <b>{course}</b> &nbsp;/&nbsp; {doc.session_title}
          {onEdit && (
            <button className="btn btn-ghost btn-sm" style={{ float: "right" }} onClick={onEdit}>
              ✎ Update material
            </button>
          )}
        </div>
        <h1 className="article-title">{doc.session_title}</h1>
        <div className="article-meta">
          {doc.module && <span className="chip chip-muted">{doc.module}</span>}
          <span className="chip">Reading material</span>
        </div>
        {doc.outcomes?.length > 0 && (
          <details className="outcomes" open>
            <summary>Learning outcomes ({doc.outcomes.length})</summary>
            <div className="outcomes-list">
              {doc.outcomes.map((o, i) => (
                <span key={i} className="chip chip-muted">
                  {o}
                </span>
              ))}
            </div>
          </details>
        )}
      </div>
      <div className="article-body">
        <Markdown>{doc.text}</Markdown>
      </div>
    </article>
  );
}
