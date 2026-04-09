export default function Feedback({ result }) {
  return (
    <section className="card">
      <div className="card-head">
        <h3>Retroalimentación clínica</h3>
        <span className={`status-pill ${result?.es_correcta ? "ok" : "warn"}`}>
          {result?.es_correcta ? "Correcta" : "Requiere ajuste"}
        </span>
      </div>

      {result ? (
        <div className="feedback-grid">
          <div className="feedback-box">
            <span>Precisión</span>
            <strong>{result.precision}%</strong>
          </div>
          <div className="feedback-box">
            <span>Ángulo detectado</span>
            <strong>{result.angulo_detectado}°</strong>
          </div>
          <div className="feedback-message">
            <span>Comentario</span>
            <p>{result.feedback}</p>
          </div>
        </div>
      ) : (
        <p className="muted">Aún no se ha ejecutado una evaluación del ejercicio.</p>
      )}
    </section>
  );
}
