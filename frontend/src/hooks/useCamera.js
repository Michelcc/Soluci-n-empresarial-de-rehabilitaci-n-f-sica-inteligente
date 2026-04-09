import { useEffect, useState } from "react";

export default function useCamera() {
  const [streamReady, setStreamReady] = useState(false);
  const [cameraError, setCameraError] = useState("");
  const [stream, setStream] = useState(null);

  async function startCamera() {
    try {
      if (!navigator.mediaDevices?.getUserMedia) {
        throw new Error("El navegador no soporta acceso a camara.");
      }

      if (stream) {
        setStreamReady(true);
        setCameraError("");
        return stream;
      }

      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: {
          width: { ideal: 1280 },
          height: { ideal: 720 },
          facingMode: "user"
        },
        audio: false
      });

      setStream(mediaStream);
      setStreamReady(true);
      setCameraError("");
      return mediaStream;
    } catch (error) {
      setStreamReady(false);
      setCameraError(error.message || "No fue posible acceder a la camara.");
      return null;
    }
  }

  function stopCamera() {
    if (stream) {
      stream.getTracks().forEach((track) => track.stop());
      setStream(null);
    }

    setStreamReady(false);
  }

  useEffect(() => {
    return () => {
      if (stream) {
        stream.getTracks().forEach((track) => track.stop());
      }
    };
  }, [stream]);

  return {
    streamReady,
    cameraError,
    stream,
    startCamera,
    stopCamera
  };
}
