class OpenCVCaptureService:
    def capture_from_source(self, source: str = "webcam") -> dict:
        return {
            "source": source,
            "status": "ready",
            "message": "Captura inicializada correctamente."
        }
