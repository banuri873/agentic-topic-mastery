import { Routes, Route } from "react-router-dom";
import { WorkspaceProvider } from "./context/Workspace.jsx";
import ProtectedRoute from "./components/ProtectedRoute.jsx";
import Sidebar from "./components/Sidebar.jsx";
import Login from "./pages/Login.jsx";
import ContentLibrary from "./pages/ContentLibrary.jsx";
import RubricView from "./pages/RubricView.jsx";
import FeedbackRulesView from "./pages/FeedbackRulesView.jsx";
import Generate from "./pages/Generate.jsx";
import History from "./pages/History.jsx";

export default function App() {
  return (
    <Routes>
      {/* Public — the only route reachable without a session. */}
      <Route path="/login" element={<Login />} />

      {/* Everything else lives behind the auth gate. WorkspaceProvider stays inside so its first
          course fetch only runs once the user is signed in. */}
      <Route
        path="/*"
        element={
          <ProtectedRoute>
            <WorkspaceProvider>
              <div className="app">
                <Sidebar />
                <main className="main">
                  <Routes>
                    <Route path="/" element={<ContentLibrary />} />
                    <Route path="/generate" element={<Generate />} />
                    <Route path="/run/:runId" element={<Generate />} />
                    <Route path="/history" element={<History />} />
                    <Route path="/rubric" element={<RubricView />} />
                    <Route path="/learned" element={<FeedbackRulesView />} />
                  </Routes>
                </main>
              </div>
            </WorkspaceProvider>
          </ProtectedRoute>
        }
      />
    </Routes>
  );
}
