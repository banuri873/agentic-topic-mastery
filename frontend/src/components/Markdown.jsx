import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeRaw from "rehype-raw";
import rehypeHighlight from "rehype-highlight";

// Renders trusted course Markdown: GFM tables/strikethrough, raw HTML (<details>, <img>…),
// and syntax-highlighted code blocks.
const REMARK = [remarkGfm];
const REHYPE = [rehypeRaw, [rehypeHighlight, { detect: true, ignoreMissing: true }]];

export default function Markdown({ children }) {
  return (
    <div className="prose">
      <ReactMarkdown remarkPlugins={REMARK} rehypePlugins={REHYPE}>
        {children || ""}
      </ReactMarkdown>
    </div>
  );
}
