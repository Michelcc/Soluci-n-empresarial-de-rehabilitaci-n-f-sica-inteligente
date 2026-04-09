from functools import wraps

from flask import jsonify, request
import jwt

from app.adapters.output.repository_adapter import repository
from app.infrastructure.auth.jwt_service import JWTService

jwt_service = JWTService()


def auth_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        authorization = request.headers.get("Authorization", "")
        token = authorization.removeprefix("Bearer ").strip()
        if not token:
            return jsonify({"error": "Token requerido."}), 401

        try:
            payload = jwt_service.decode(token)
        except jwt.PyJWTError:
            return jsonify({"error": "Token inválido o vencido."}), 401

        usuario = repository.get_user_by_id(int(payload["sub"]))
        if not usuario:
            return jsonify({"error": "Usuario no autorizado."}), 401

        request.current_user = usuario
        return func(*args, **kwargs)

    return wrapper
