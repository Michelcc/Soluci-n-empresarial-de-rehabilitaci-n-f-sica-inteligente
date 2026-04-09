async function runHealthCheck() {
    const output = document.getElementById("console-output");
    output.textContent = "Consultando servicio...";

    try {
        const response = await fetch("/health");
        const data = await response.json();
        output.textContent = JSON.stringify(data, null, 2);
    } catch (error) {
        output.textContent = `No se pudo consultar el backend: ${error.message}`;
    }
}

const healthButton = document.getElementById("run-health");
if (healthButton) {
    healthButton.addEventListener("click", runHealthCheck);
}
