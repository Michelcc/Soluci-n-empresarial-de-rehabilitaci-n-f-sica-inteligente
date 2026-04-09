from flask import Blueprint, jsonify

from app.adapters.output.repository_adapter import repository

session_blueprint = Blueprint("sesiones", __name__)


@session_blueprint.get("/sesiones")
def listar_sesiones():
    return jsonify(
        {
            "message": "Listado de sesiones disponible.",
            "data": repository.list_sessions(),
        }
    )


@session_blueprint.get("/sesiones/<int:session_id>")
def obtener_sesion(session_id: int):
    session = repository.get_session_by_id(session_id)
    if not session:
        return jsonify({"error": "Sesion no encontrada."}), 404

    return jsonify(
        {
            "message": "Detalle de sesion obtenido correctamente.",
            "data": session,
        }
    )
