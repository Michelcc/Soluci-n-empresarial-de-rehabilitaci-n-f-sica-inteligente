import { useEffect, useState } from "react";

import Camera from "../components/Camera";
import ExercisePlayer from "../components/ExercisePlayer";
import Feedback from "../components/Feedback";
import useCamera from "../hooks/useCamera";
import { executeExercise, getExercises } from "../services/api";

export default function Exercise({ user }) {
  const { streamReady, cameraError, stream, startCamera, stopCamera } = useCamera();
  const [exercise, setExercise] = useState(null);
  const [result, setResult] = useState(null);
  const [processing, setProcessing] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    getExercises().then((response) => {
      setExercise(response.data[0]);
    });
  }, []);

  async function handleStart() {
    if (!exercise || !user) {
      return;
    }

    const activeStream = await startCamera();
    if (!activeStream) {
      return;
    }

    setProcessing(true);
    setError("");

    try {
      const response = await executeExercise({
        usuario_id: user.id,
        ejercicio_id: exercise.id,
        frame_data: "frame_payload_desde_frontend"
      });
      setResult(response.data);
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setProcessing(false);
    }
  }

  if (!exercise) {
    return <p className="muted">Cargando ejercicio...</p>;
  }

  return (
    <div className="stack">
      <section className="exercise-banner">
        <div>
          <span className="eyebrow">Evaluacion conectada</span>
          <h2>Sesion de ejercicio para {user?.nombre}</h2>
          <p>
            Esta pantalla envia el ejercicio al backend principal y el backend consulta
            el modulo ai_service para analizar la postura.
          </p>
        </div>
        <div className="mini-status">
          <span>Usuario activo</span>
          <strong>{user?.email}</strong>
        </div>
      </section>

      {error ? <p className="error-text">{error}</p> : null}

      <div className="exercise-layout">
        <Camera
          streamReady={streamReady}
          cameraError={cameraError}
          stream={stream}
          onStop={stopCamera}
        />
        <ExercisePlayer exercise={exercise} onStart={handleStart} isProcessing={processing} />
        <Feedback result={result} />
      </div>
    </div>
  );
}
