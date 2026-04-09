import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import { login, registerUser } from "../services/api";

export default function Login({ user, onAuthSuccess }) {
  const navigate = useNavigate();
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({
    email: "demo@empresa.com",
    password: "1234"
  });
  const [registerForm, setRegisterForm] = useState({
    nombre: "",
    email: "",
    password: "",
    rol: "paciente"
  });
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (user) {
      navigate("/dashboard");
    }
  }, [user, navigate]);

  async function completeLogin(email, password) {
    const response = await login({ email, password });
    localStorage.setItem("token", response.token);
    localStorage.setItem("user", JSON.stringify(response.usuario));
    onAuthSuccess(response.usuario);
    navigate("/dashboard");
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setSuccess("");

    try {
      await completeLogin(form.email, form.password);
    } catch (submitError) {
      setError(submitError.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleRegister(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setSuccess("");

    try {
      await registerUser(registerForm);
      setSuccess("Cuenta creada correctamente. Ingresando al sistema...");
      await completeLogin(registerForm.email, registerForm.password);
    } catch (submitError) {
      setError(submitError.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="hero-layout">
      <article className="hero-panel-ui">
        <span className="eyebrow">Acceso seguro</span>
        <h2>Ingreso institucional al sistema de rehabilitacion</h2>
        <p>
          Gestiona pacientes, visualiza sesiones y ejecuta validaciones posturales
          desde una interfaz preparada para entornos clinicos y empresariales.
        </p>
      </article>

      <div className="card form-card">
        <div className="card-head">
          <h3>{mode === "login" ? "Iniciar sesion" : "Crear cuenta"}</h3>
          <span className="tag">{mode === "login" ? "JWT" : "Registro"}</span>
        </div>

        <div className="switcher">
          <button
            className={mode === "login" ? "switcher-button active" : "switcher-button"}
            onClick={() => {
              setMode("login");
              setError("");
              setSuccess("");
            }}
            type="button"
          >
            Iniciar sesion
          </button>
          <button
            className={mode === "register" ? "switcher-button active" : "switcher-button"}
            onClick={() => {
              setMode("register");
              setError("");
              setSuccess("");
            }}
            type="button"
          >
            Crear cuenta
          </button>
        </div>

        {mode === "login" ? (
          <form className="inner-form" onSubmit={handleSubmit}>
            <label>
              Correo
              <input
                type="email"
                value={form.email}
                onChange={(event) => setForm({ ...form, email: event.target.value })}
              />
            </label>

            <label>
              Contrasena
              <input
                type="password"
                value={form.password}
                onChange={(event) => setForm({ ...form, password: event.target.value })}
              />
            </label>

            {error ? <p className="error-text">{error}</p> : null}
            {success ? <p className="success-text">{success}</p> : null}

            <button className="primary-button" type="submit" disabled={loading}>
              {loading ? "Validando..." : "Entrar al panel"}
            </button>
          </form>
        ) : (
          <form className="inner-form" onSubmit={handleRegister}>
            <label>
              Nombre
              <input
                type="text"
                value={registerForm.nombre}
                onChange={(event) =>
                  setRegisterForm({ ...registerForm, nombre: event.target.value })
                }
              />
            </label>

            <label>
              Correo
              <input
                type="email"
                value={registerForm.email}
                onChange={(event) =>
                  setRegisterForm({ ...registerForm, email: event.target.value })
                }
              />
            </label>

            <label>
              Contrasena
              <input
                type="password"
                value={registerForm.password}
                onChange={(event) =>
                  setRegisterForm({ ...registerForm, password: event.target.value })
                }
              />
            </label>

            <label>
              Rol
              <select
                value={registerForm.rol}
                onChange={(event) =>
                  setRegisterForm({ ...registerForm, rol: event.target.value })
                }
              >
                <option value="paciente">Paciente</option>
                <option value="especialista">Especialista</option>
                <option value="admin">Administrador</option>
              </select>
            </label>

            {error ? <p className="error-text">{error}</p> : null}
            {success ? <p className="success-text">{success}</p> : null}

            <button className="primary-button" type="submit" disabled={loading}>
              {loading ? "Creando..." : "Crear cuenta"}
            </button>
          </form>
        )}
      </div>
    </section>
  );
}
