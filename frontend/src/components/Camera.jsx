export default function Camera({ streamReady, cameraError }) {
  return (
    <section className="card camera-card">
      <div className="card-head">
        <h3>Cámara del paciente</h3>
        <span className={`status-pill ${streamReady ? "ok" : "idle"}`}>
          {streamReady ? "Activa" : "Inactiva"}
        </span>
      </div>

      <div className="camera-preview">
        {streamReady ? (
          <div className="camera-live">Streaming listo para captura y evaluación.</div>
        ) : (
          <div className="camera-placeholder">
            {cameraError || "Activa la cámara para iniciar el análisis postural."}
          </div>
        )}
      </div>
    </section>
  );
}
