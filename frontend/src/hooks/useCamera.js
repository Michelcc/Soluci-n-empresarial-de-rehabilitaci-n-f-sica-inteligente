import { useState } from "react";

export default function useCamera() {
  const [streamReady, setStreamReady] = useState(false);
  const [cameraError, setCameraError] = useState("");

  async function startCamera() {
    try {
      if (!navigator.mediaDevices?.getUserMedia) {
        throw new Error("El navegador no soporta acceso a cámara.");
      }

      await navigator.mediaDevices.getUserMedia({ video: true });
      setStreamReady(true);
      setCameraError("");
    } catch (error) {
      setStreamReady(false);
      setCameraError(error.message);
    }
  }

  return {
    streamReady,
    cameraError,
    startCamera
  };
}
