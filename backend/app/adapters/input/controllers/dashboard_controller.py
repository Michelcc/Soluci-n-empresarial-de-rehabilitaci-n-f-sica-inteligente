from flask import Blueprint, jsonify

from app.adapters.output.repository_adapter import repository

dashboard_blueprint = Blueprint("dashboard", __name__)


@dashboard_blueprint.get("/dashboard/overview")
def dashboard_overview():
    return jsonify(
        {
            "message": "Resumen ejecutivo del sistema.",
            "data": repository.get_dashboard_metrics(),
        }
    )
