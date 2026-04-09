from flask import Blueprint, jsonify, request

from app.adapters.output.ai_adapter import ai_service
from app.adapters.output.repository_adapter import repository
from app.application.dtos.ejercicio_dto import EjercicioDTO
from app.application.use_cases.ejecutar_ejercicio import EjecutarEjercicioUseCase
from app.middleware.auth_middleware import auth_required
from app.utils.validators import require_fields

ejercicio_blueprint = Blueprint("ejercicios", __name__)


@ejercicio_blueprint.get("/ejercicios")
def listar_ejercicios():
    ejercicios = repository.list_exercises()
    response = [EjercicioDTO.from_entity(item).to_dict() for item in ejercicios]
    return jsonify(
        {
            "message": "Catalogo de ejercicios disponible.",
            "data": response,
        }
    )


@ejercicio_blueprint.post("/ejercicios/ejecutar")
@auth_required
def ejecutar_ejercicio():
    data = request.get_json(silent=True) or {}
    faltantes = require_fields(data, ["usuario_id", "ejercicio_id", "frame_data"])
    if faltantes:
        return jsonify({"error": f"Faltan campos: {', '.join(faltantes)}"}), 400

    try:
        use_case = EjecutarEjercicioUseCase(
            exercise_repository=repository,
            session_repository=repository,
            ai_service=ai_service,
        )
        resultado = use_case.execute(
            usuario_id=int(data["usuario_id"]),
            ejercicio_id=int(data["ejercicio_id"]),
            frame_data=data["frame_data"],
        )
        return jsonify({"message": "Sesion registrada correctamente.", "data": resultado}), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
