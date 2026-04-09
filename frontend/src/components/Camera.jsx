import { useEffect, useRef } from "react";

export default function Camera({ streamReady, cameraError, stream, onStop }) {
  const videoRef = useRef(null);

  useEffect(() => {
    if (videoRef.current && stream) {
      videoRef.current.srcObject = stream;
    }
  }, [stream]);

  return (
    <section className="card camera-card">
      <div className="card-head">
        <h3>Camara del paciente</h3>
        <div className="camera-actions">
          <span className={`status-pill ${streamReady ? "ok" : "idle"}`}>
            {streamReady ? "Activa" : "Inactiva"}
          </span>
          {streamReady ? (
            <button className="ghost-button" onClick={onStop} type="button">
              Apagar
            </button>
          ) : null}
        </div>
      </div>

      <div className="camera-preview">
        {streamReady && stream ? (
          <video
            ref={videoRef}
            className="camera-video"
            autoPlay
            muted
            playsInline
          />
        ) : (
          <div className="camera-placeholder">
            {cameraError || "Activa la camara para iniciar el analisis postural."}
          </div>
        )}
      </div>
    </section>
  );
}
