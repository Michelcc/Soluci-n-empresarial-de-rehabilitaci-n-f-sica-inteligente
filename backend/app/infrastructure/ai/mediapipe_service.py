class MediaPipeService:
    def detect_angle(self, frame_data: str) -> float:
        # Punto de integración futuro con MediaPipe.
        # Por ahora devuelve un valor simulando el análisis del frame.
        if not frame_data:
            return 0.0
        return 92.5
