import { useNavigate, useSearchParams } from "react-router-dom";

// Selection (course/session) lives ONLY in the URL query string (see context/Workspace.jsx).
// Bare-path navigation drops that query string and wipes the selection on every page hop, so
// these helpers carry the current search params across in-app navigation.

// For <Link>/<NavLink> `to=`: append the current query string to a path. NavLink's active state
// still matches on pathname alone, so highlighting is unaffected.
export function withParams(path, searchParams) {
  const search = searchParams?.toString();
  return search ? `${path}?${search}` : path;
}

// A navigate() that preserves the current query string. Use in place of useNavigate() wherever the
// target is a bare path (e.g. "/generate") or a path with its own params (e.g. `/run/:id`).
export function useKeepSearch() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  return (to, options) => navigate(withParams(to, searchParams), options);
}
