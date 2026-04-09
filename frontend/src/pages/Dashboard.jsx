import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { getDashboardOverview, getExercises, getSessions, getUsers } from "../services/api";

export default function Dashboard({ user }) {
  const [overview, setOverview] = useState(null);
  const [users, setUsers] = useState([]);
  const [sessions, setSessions] = useState([]);
  const [exercises, setExercises] = useState([]);

  useEffect(() => {
    async function loadData() {
      const [overviewData, usersData, sessionsData, exercisesData] = await Promise.all([
        getDashboardOverview(),
        getUsers(),
        getSessions(),
        getExercises()
      ]);

      setOverview(overviewData.data);
      setUsers(usersData.data);
      setSessions(sessionsData.data);
      setExercises(exercisesData.data);
    }

    loadData().catch(() => {
      setOverview(null);
    });
  }, []);

  return (
    <div className="stack">
      <section className="welcome-panel">
        <div>
          <span className="eyebrow">Sesion activa</span>
          <h2>Bienvenido, {user?.nombre || "usuario"}.</h2>
          <p>
            Tu panel ya esta conectado con backend, MySQL y el servicio de inteligencia
            artificial para analisis postural.
          </p>
        </div>
        <div className="status-grid">
          <div className="mini-status">
            <span>Rol</span>
            <strong>{user?.rol || "paciente"}</strong>
          </div>
          <div className="mini-status">
            <span>AI Service</span>
            <strong>
              {overview?.ai_service?.available ? "Conectado" : "Sin conexion"}
            </strong>
          </div>
        </div>
      </section>

      <section className="metrics-grid">
        <article className="metric-card-ui">
          <span>Usuarios</span>
          <strong>{overview?.total_usuarios ?? 0}</strong>
        </article>
        <article className="metric-card-ui">
          <span>Ejercicios</span>
          <strong>{overview?.total_ejercicios ?? 0}</strong>
        </article>
        <article className="metric-card-ui">
          <span>Sesiones</span>
          <strong>{overview?.total_sesiones ?? 0}</strong>
        </article>
        <article className="metric-card-ui">
          <span>Precision promedio</span>
          <strong>{overview?.precision_promedio ?? 0}%</strong>
        </article>
      </section>

      <section className="split-layout">
        <article className="card">
          <div className="card-head">
            <h3>Usuarios registrados</h3>
            <span className="tag">{users.length}</span>
          </div>
          <div className="list-block">
            {users.map((listedUser) => (
              <div className="list-item" key={listedUser.id}>
                <div>
                  <strong>{listedUser.nombre}</strong>
                  <p>{listedUser.email}</p>
                </div>
                <span className="tag">{listedUser.rol}</span>
              </div>
            ))}
          </div>
        </article>

        <article className="card">
          <div className="card-head">
            <h3>Sesiones recientes</h3>
            <span className="tag">{sessions.length}</span>
          </div>
          <div className="list-block">
            {sessions.map((session) => (
              <div className="list-item" key={session.id}>
                <div>
                  <strong>{session.usuario}</strong>
                  <p>{session.ejercicio}</p>
                </div>
                <span className="status-pill ok">{session.precision_promedio}%</span>
              </div>
            ))}
          </div>
        </article>
      </section>

      <section className="card">
        <div className="card-head">
          <h3>Catalogo de ejercicios</h3>
          <Link className="primary-button small-button" to="/exercise">
            Ir a ejercicio
          </Link>
        </div>
        <div className="exercise-cards">
          {exercises.map((exercise) => (
            <article className="exercise-card" key={exercise.id}>
              <span className="tag">{exercise.zona_corporal}</span>
              <h4>{exercise.nombre}</h4>
              <p>{exercise.descripcion}</p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
