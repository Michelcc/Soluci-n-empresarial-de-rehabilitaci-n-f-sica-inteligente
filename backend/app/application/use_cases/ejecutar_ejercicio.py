from app.domain.entities.sesion import Sesion
from app.domain.rules.validacion_postura import validar_postura


class EjecutarEjercicioUseCase:
    def __init__(self, exercise_repository, session_repository, ai_service):
        self.exercise_repository = exercise_repository
        self.session_repository = session_repository
        self.ai_service = ai_service

    def execute(self, usuario_id: int, ejercicio_id: int, frame_data: str) -> dict:
        ejercicio = self.exercise_repository.get_exercise_by_id(ejercicio_id)
        if not ejercicio:
            raise ValueError("El ejercicio no existe.")

        angulo = self.ai_service.detect_angle(
            frame_data,
            angle_min=ejercicio.angulo_minimo,
            angle_max=ejercicio.angulo_maximo,
        )
        resultado = validar_postura(
            angulo=angulo,
            angulo_minimo=ejercicio.angulo_minimo,
            angulo_maximo=ejercicio.angulo_maximo,
        )

        sesion = Sesion(
            id=None,
            usuario_id=usuario_id,
            ejercicio_id=ejercicio_id,
            estado="completada" if resultado.es_correcta else "correccion",
            precision_promedio=resultado.precision,
            feedback=resultado.feedback,
        )
        sesion_guardada = self.session_repository.create_session(sesion)

        return {
            "sesion_id": sesion_guardada.id,
            "angulo_detectado": angulo,
            "precision": resultado.precision,
            "es_correcta": resultado.es_correcta,
            "feedback": resultado.feedback,
        }
