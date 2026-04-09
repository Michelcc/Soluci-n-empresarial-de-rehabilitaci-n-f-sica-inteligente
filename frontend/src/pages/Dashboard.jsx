import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { getDashboardOverview, getExercises, getSessions, getUsers } from "../services/api";

export default function Dashboard() {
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
          <span>Precisión promedio</span>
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
            {users.map((user) => (
              <div className="list-item" key={user.id}>
                <div>
                  <strong>{user.nombre}</strong>
                  <p>{user.email}</p>
                </div>
                <span className="tag">{user.rol}</span>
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
          <h3>Catálogo de ejercicios</h3>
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
