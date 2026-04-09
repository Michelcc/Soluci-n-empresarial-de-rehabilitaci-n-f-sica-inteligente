const API_BASE_URL = "http://127.0.0.1:5000/api";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.token ? { Authorization: `Bearer ${options.token}` } : {})
    },
    ...options
  });

  const payload = await response.json();

  if (!response.ok) {
    throw new Error(payload.error || "Ocurrio un error en la solicitud.");
  }

  return payload;
}

export function login(credentials) {
  return request("/auth/login", {
    method: "POST",
    body: JSON.stringify(credentials)
  });
}

export function registerUser(data) {
  return request("/usuarios", {
    method: "POST",
    body: JSON.stringify(data)
  });
}

export function getDashboardOverview() {
  return request("/dashboard/overview");
}

export function getUsers() {
  return request("/usuarios");
}

export function getSessions() {
  return request("/sesiones");
}

export function getExercises() {
  return request("/ejercicios");
}

export function executeExercise(data) {
  const token = localStorage.getItem("token");

  return request("/ejercicios/ejecutar", {
    method: "POST",
    token,
    body: JSON.stringify(data)
  });
}
