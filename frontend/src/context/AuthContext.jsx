import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { api } from "../lib/api.js";

// Holds the signed-in user (from /api/auth/me). Because auth is mandatory, the whole app shell is
// rendered inside a ProtectedRoute that waits on `loading` and bounces to /login when `user` is null.
const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const refresh = useCallback(async () => {
    setLoading(true);
    try {
      const d = await api.getMe();       // silent on 401 → user stays null (no redirect loop)
      setUser(d.user || null);
    } catch {
      setUser(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { refresh(); }, [refresh]);

  const logout = useCallback(async () => {
    try { await api.logout(); } catch { /* ignore — clear locally regardless */ }
    setUser(null);
    window.location.href = "/login";
  }, []);

  return (
    <AuthContext.Provider value={{ user, isAdmin: !!user?.is_admin, loading, logout, refresh }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used within an AuthProvider");
  return ctx;
}
