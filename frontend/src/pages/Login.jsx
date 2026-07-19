import { useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext.jsx";

// The sign-in screen. Uses a plain <a> for the login link: it's a top-level navigation to the OIDC
// provider (Google), not a fetch, so react-router's navigate() would be wrong here.
export default function Login() {
  const { user, loading } = useAuth();
  const navigate = useNavigate();

  // If already signed in (e.g. navigated to /login manually), send them into the app.
  useEffect(() => {
    if (!loading && user) navigate("/", { replace: true });
  }, [loading, user, navigate]);

  return (
    <div className="login-screen">
      <div className="login-card">
        <div className="login-mark">◆</div>
        <h1 className="login-title">Agentic MCQs Auto-Generation Workflow</h1>
        <p className="login-sub">Sign in with your <strong>@nxtwave.co.in</strong> Google account to continue.</p>
        <a className="btn btn-primary login-btn" href="/api/auth/login">
          <span className="login-g">G</span> Sign in with Google
        </a>
      </div>
    </div>
  );
}
