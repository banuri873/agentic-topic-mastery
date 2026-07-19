import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext.jsx";
import Loading from "./Loading.jsx";

// Gates the app shell: wait while the /api/auth/me probe is in flight, then either render the app
// (signed in) or bounce to the login screen. Auth is mandatory, so there is no open path.
export default function ProtectedRoute({ children }) {
  const { user, loading } = useAuth();
  if (loading) return <Loading label="Checking your session…" />;
  if (!user) return <Navigate to="/login" replace />;
  return children;
}
