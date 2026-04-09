class MediaPipePoseService:
    def detect_landmarks(self, frame_data: str) -> dict:
        if not frame_data:
            return {
                "detected": False,
                "landmarks": [],
                "message": "No se recibio informacion del frame."
            }

        # Punto de integracion futuro con MediaPipe.
        return {
            "detected": True,
            "landmarks": [
                {"name": "shoulder", "x": 0.42, "y": 0.31},
                {"name": "elbow", "x": 0.51, "y": 0.48},
                {"name": "wrist", "x": 0.57, "y": 0.66}
            ],
            "message": "Landmarks detectados correctamente."
        }
