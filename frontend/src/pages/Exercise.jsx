import { useEffect, useState } from "react";

import Camera from "../components/Camera";
import ExercisePlayer from "../components/ExercisePlayer";
import Feedback from "../components/Feedback";
import useCamera from "../hooks/useCamera";
import { executeExercise, getExercises } from "../services/api";

export default function Exercise() {
  const { streamReady, cameraError, startCamera } = useCamera();
  const [exercise, setExercise] = useState(null);
  const [result, setResult] = useState(null);
  const [processing, setProcessing] = useState(false);

  useEffect(() => {
    getExercises().then((response) => {
      setExercise(response.data[0]);
    });
  }, []);

  async function handleStart() {
    if (!exercise) {
      return;
    }

    startCamera();
    setProcessing(true);

    try {
      const response = await executeExercise({
        usuario_id: 1,
        ejercicio_id: exercise.id,
        frame_data: "frame_payload_desde_frontend"
      });
      setResult(response.data);
    } finally {
      setProcessing(false);
    }
  }

  if (!exercise) {
    return <p className="muted">Cargando ejercicio...</p>;
  }

  return (
    <div className="exercise-layout">
      <Camera streamReady={streamReady} cameraError={cameraError} />
      <ExercisePlayer exercise={exercise} onStart={handleStart} isProcessing={processing} />
      <Feedback result={result} />
    </div>
  );
}
