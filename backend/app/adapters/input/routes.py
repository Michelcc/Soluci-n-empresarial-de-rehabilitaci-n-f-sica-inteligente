from flask import Flask, jsonify, render_template

from app.adapters.input.controllers.auth_controller import auth_blueprint
from app.adapters.input.controllers.dashboard_controller import dashboard_blueprint
from app.adapters.input.controllers.ejercicio_controller import ejercicio_blueprint
from app.adapters.input.controllers.session_controller import session_blueprint
from app.adapters.input.controllers.usuario_controller import usuario_blueprint
from app.config.settings import settings


API_ENDPOINTS = [
    {
        "method": "GET",
        "path": "/health",
        "title": "Health Check",
        "description": "Verifica el estado general del backend y confirma disponibilidad del servicio.",
        "auth": "No requerida",
        "sample": None,
    },
    {
        "method": "GET",
        "path": "/api/dashboard/overview",
        "title": "Dashboard Ejecutivo",
        "description": "Entrega metricas clave para una vista gerencial o de seguimiento operativo.",
        "auth": "No requerida",
        "sample": None,
    },
    {
        "method": "POST",
        "path": "/api/usuarios",
        "title": "Registro de Usuarios",
        "description": "Crea un nuevo paciente, especialista o administrador dentro de la plataforma.",
        "auth": "No requerida",
        "sample": {
            "nombre": "Michel Frederik",
            "email": "michel@empresa.com",
            "password": "1234",
            "rol": "paciente",
        },
    },
    {
        "method": "GET",
        "path": "/api/usuarios",
        "title": "Listado de Usuarios",
        "description": "Consulta todos los usuarios registrados y sus roles operativos.",
        "auth": "No requerida",
        "sample": None,
    },
    {
        "method": "POST",
        "path": "/api/auth/login",
        "title": "Autenticacion",
        "description": "Valida credenciales y retorna un token JWT para consumir endpoints protegidos.",
        "auth": "No requerida",
        "sample": {
            "email": "michel@empresa.com",
            "password": "1234",
        },
    },
    {
        "method": "GET",
        "path": "/api/ejercicios",
        "title": "Catalogo de Ejercicios",
        "description": "Lista los ejercicios configurados para rehabilitacion fisica.",
        "auth": "No requerida",
        "sample": None,
    },
    {
        "method": "POST",
        "path": "/api/ejercicios/ejecutar",
        "title": "Ejecucion de Ejercicio",
        "description": "Procesa un frame, evalua la postura y registra la sesion del paciente.",
        "auth": "Bearer Token",
        "sample": {
            "usuario_id": 1,
            "ejercicio_id": 1,
            "frame_data": "frame_en_base64_o_payload_simulado",
        },
    },
    {
        "method": "GET",
        "path": "/api/sesiones",
        "title": "Listado de Sesiones",
        "description": "Consulta las sesiones registradas para control y seguimiento.",
        "auth": "No requerida",
        "sample": None,
    },
    {
        "method": "GET",
        "path": "/api/usuarios/1/historial",
        "title": "Historial Clinico",
        "description": "Obtiene el historial de sesiones y retroalimentacion de un paciente.",
        "auth": "Bearer Token",
        "sample": None,
    },
]


OPENAPI_SPEC = {
    "openapi": "3.0.3",
    "info": {
        "title": "Rehabilitacion System API",
        "version": "1.0.0",
        "description": "API para gestion de pacientes, ejercicios, sesiones y metricas de rehabilitacion fisica.",
    },
    "servers": [{"url": "http://127.0.0.1:5000"}],
    "paths": {
        "/health": {"get": {"summary": "Health check", "responses": {"200": {"description": "Servicio operativo"}}}},
        "/api/dashboard/overview": {"get": {"summary": "Metricas del dashboard", "responses": {"200": {"description": "Resumen ejecutivo"}}}},
        "/api/usuarios": {
            "get": {"summary": "Lista usuarios", "responses": {"200": {"description": "Usuarios encontrados"}}},
            "post": {"summary": "Crea usuario", "responses": {"201": {"description": "Usuario creado"}}},
        },
        "/api/auth/login": {"post": {"summary": "Inicia sesion", "responses": {"200": {"description": "Token emitido"}}}},
        "/api/ejercicios": {"get": {"summary": "Lista ejercicios", "responses": {"200": {"description": "Ejercicios encontrados"}}}},
        "/api/ejercicios/ejecutar": {"post": {"summary": "Procesa ejercicio", "responses": {"201": {"description": "Sesion registrada"}}}},
        "/api/sesiones": {"get": {"summary": "Lista sesiones", "responses": {"200": {"description": "Sesiones encontradas"}}}},
    },
}


def register_routes(app: Flask) -> None:
    @app.get("/")
    def landing():
        return render_template(
            "landing.html",
            app_name=settings.app_name,
            environment=settings.environment,
            endpoints=API_ENDPOINTS,
        )

    @app.get("/docs")
    def docs():
        return render_template("docs.html", app_name=settings.app_name, endpoints=API_ENDPOINTS)

    @app.get("/dashboard")
    def dashboard():
        return render_template("dashboard.html", app_name=settings.app_name)

    @app.get("/swagger")
    def swagger():
        return render_template("swagger.html", app_name=settings.app_name)

    @app.get("/openapi.json")
    def openapi():
        return jsonify(OPENAPI_SPEC)

    @app.get("/health")
    def healthcheck():
        return jsonify(
            {
                "status": "ok",
                "service": settings.app_name,
                "environment": settings.environment,
                "version": "1.0.0",
                "docs": "/docs",
                "swagger": "/swagger",
                "dashboard": "/dashboard",
            }
        )

    app.register_blueprint(auth_blueprint, url_prefix="/api")
    app.register_blueprint(usuario_blueprint, url_prefix="/api")
    app.register_blueprint(ejercicio_blueprint, url_prefix="/api")
    app.register_blueprint(session_blueprint, url_prefix="/api")
    app.register_blueprint(dashboard_blueprint, url_prefix="/api")
