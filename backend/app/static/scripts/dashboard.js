async function loadDashboard() {
    const response = await fetch("/api/dashboard/overview");
    const payload = await response.json();
    const data = payload.data || {};

    document.getElementById("metric-users").textContent = data.total_usuarios ?? 0;
    document.getElementById("metric-exercises").textContent = data.total_ejercicios ?? 0;
    document.getElementById("metric-sessions").textContent = data.total_sesiones ?? 0;
    document.getElementById("metric-precision").textContent = `${data.precision_promedio ?? 0}%`;
    document.getElementById("metric-success").textContent = `${data.tasa_exito ?? 0}%`;

    const container = document.getElementById("recent-sessions");
    const sessions = data.sesiones_recientes || [];
    if (!sessions.length) {
        container.innerHTML = "<p>No hay sesiones registradas aun.</p>";
        return;
    }

    container.innerHTML = sessions.map((session) => `
        <article class="docs-endpoint">
            <div class="docs-endpoint-head">
                <span class="badge badge-${session.estado === "completada" ? "get" : "post"}">${session.estado}</span>
                <strong>${session.usuario}</strong>
            </div>
            <p>Ejercicio: ${session.ejercicio}</p>
            <p>Precision: ${session.precision_promedio}%</p>
            <p>Fecha: ${session.creado_en}</p>
        </article>
    `).join("");
}

const refreshButton = document.getElementById("refresh-dashboard");
if (refreshButton) {
    refreshButton.addEventListener("click", loadDashboard);
    loadDashboard();
}
