export default function ExercisePlayer({ exercise, onStart, isProcessing }) {
  return (
    <section className="card">
      <div className="card-head">
        <h3>Guía del ejercicio</h3>
        <span className="tag">{exercise.zona_corporal}</span>
      </div>

      <div className="exercise-summary">
        <h2>{exercise.nombre}</h2>
        <p>{exercise.descripcion}</p>
        <div className="stats-row">
          <div>
            <span>Repeticiones</span>
            <strong>{exercise.repeticiones_objetivo}</strong>
          </div>
          <div>
            <span>Ángulo ideal</span>
            <strong>
              {exercise.angulo_minimo}° - {exercise.angulo_maximo}°
            </strong>
          </div>
        </div>
        <button className="primary-button" onClick={onStart} disabled={isProcessing}>
          {isProcessing ? "Procesando..." : "Simular evaluación"}
        </button>
      </div>
    </section>
  );
}
