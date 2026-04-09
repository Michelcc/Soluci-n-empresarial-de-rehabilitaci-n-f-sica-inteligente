from flask import Blueprint, jsonify, request

from app.adapters.output.repository_adapter import repository
from app.application.use_cases.historial import HistorialUseCase
from app.application.use_cases.registrar_usuario import RegistrarUsuarioUseCase
from app.middleware.auth_middleware import auth_required
from app.utils.validators import require_fields

usuario_blueprint = Blueprint("usuarios", __name__)


@usuario_blueprint.post("/usuarios")
def registrar_usuario():
    data = request.get_json(silent=True) or {}
    faltantes = require_fields(data, ["nombre", "email", "password"])
    if faltantes:
        return jsonify({"error": f"Faltan campos: {', '.join(faltantes)}"}), 400

    try:
        use_case = RegistrarUsuarioUseCase(repository)
        usuario = use_case.execute(
            nombre=data["nombre"],
            email=data["email"],
            password=data["password"],
            rol=data.get("rol", "paciente"),
        )
        return (
            jsonify(
                {
                    "message": "Usuario registrado correctamente.",
                    "data": {
                        "id": usuario.id,
                        "nombre": usuario.nombre,
                        "email": usuario.email,
                        "rol": usuario.rol,
                    },
                }
            ),
            201,
        )
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@usuario_blueprint.get("/usuarios")
def listar_usuarios():
    return jsonify(
        {
            "message": "Listado de usuarios disponible.",
            "data": repository.list_users(),
        }
    )


@usuario_blueprint.get("/usuarios/<int:usuario_id>")
def obtener_usuario(usuario_id: int):
    usuario = repository.get_user_by_id(usuario_id)
    if not usuario:
        return jsonify({"error": "Usuario no encontrado."}), 404

    return jsonify(
        {
            "message": "Detalle de usuario obtenido correctamente.",
            "data": {
                "id": usuario.id,
                "nombre": usuario.nombre,
                "email": usuario.email,
                "rol": usuario.rol,
                "creado_en": usuario.creado_en,
            },
        }
    )


@usuario_blueprint.get("/usuarios/<int:usuario_id>/historial")
@auth_required
def obtener_historial(usuario_id: int):
    use_case = HistorialUseCase(repository)
    historial = use_case.execute(usuario_id)
    return jsonify(
        {
            "message": "Historial del usuario obtenido correctamente.",
            "data": historial,
        }
    )
