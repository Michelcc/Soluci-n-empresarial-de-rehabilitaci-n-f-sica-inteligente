def validate_posture(angle: float, angle_min: float, angle_max: float) -> dict:
    if angle_min <= angle <= angle_max:
        return {
            "is_correct": True,
            "score": 100.0,
            "feedback": "Postura correcta. Continua con el ejercicio."
        }

    distance = min(abs(angle - angle_min), abs(angle - angle_max))
    score = max(0.0, round(100.0 - distance * 2, 2))

    return {
        "is_correct": False,
        "score": score,
        "feedback": "Ajusta la postura para cumplir el rango recomendado."
    }
