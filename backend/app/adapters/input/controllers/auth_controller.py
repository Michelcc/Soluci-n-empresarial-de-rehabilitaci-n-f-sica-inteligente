from flask import Blueprint, jsonify, request
from werkzeug.security import check_password_hash

from app.adapters.output.repository_adapter import repository
from app.infrastructure.auth.jwt_service import JWTService
from app.utils.validators import require_fields

auth_blueprint = Blueprint("auth", __name__)
jwt_service = JWTService()


@auth_blueprint.post("/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    faltantes = require_fields(data, ["email", "password"])
    if faltantes:
        return jsonify({"error": f"Faltan campos: {', '.join(faltantes)}"}), 400

    usuario = repository.get_user_by_email(data["email"])
    if not usuario or not check_password_hash(usuario.password_hash, data["password"]):
        return jsonify({"error": "Credenciales invalidas."}), 401

    token = jwt_service.encode(usuario.id, usuario.email, usuario.rol)
    return jsonify(
        {
            "message": "Autenticacion exitosa.",
            "token": token,
            "usuario": {
                "id": usuario.id,
                "nombre": usuario.nombre,
                "email": usuario.email,
                "rol": usuario.rol,
            },
        }
    )
