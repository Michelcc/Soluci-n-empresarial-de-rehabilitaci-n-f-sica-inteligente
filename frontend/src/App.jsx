import { useEffect, useState } from "react";
import { Link, Navigate, Route, Routes, useNavigate } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import Exercise from "./pages/Exercise";
import Login from "./pages/Login";

function ProtectedRoute({ user, children }) {
  if (!user) {
    return <Navigate to="/" replace />;
  }

  return children;
}

export default function App() {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);

  useEffect(() => {
    const storedUser = localStorage.getItem("user");
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
  }, []);

  function handleAuthSuccess(nextUser) {
    setUser(nextUser);
  }

  function handleLogout() {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    setUser(null);
    navigate("/");
  }

  return (
    <div className="app-shell">
      <header className="topbar">
        <div>
          <span className="eyebrow">Plataforma empresarial</span>
          <h1>Rehabilitacion Fisica Inteligente</h1>
        </div>
        <nav className="nav-links">
          <Link to="/">{user ? "Inicio" : "Acceso"}</Link>
          <Link to="/dashboard">Dashboard</Link>
          <Link to="/exercise">Ejercicio</Link>
          {user ? (
            <button className="ghost-button" onClick={handleLogout} type="button">
              Cerrar sesion
            </button>
          ) : null}
        </nav>
      </header>

      <main className="page-wrap">
        <Routes>
          <Route
            path="/"
            element={<Login user={user} onAuthSuccess={handleAuthSuccess} />}
          />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute user={user}>
                <Dashboard user={user} />
              </ProtectedRoute>
            }
          />
          <Route
            path="/exercise"
            element={
              <ProtectedRoute user={user}>
                <Exercise user={user} />
              </ProtectedRoute>
            }
          />
        </Routes>
      </main>
    </div>
  );
}
