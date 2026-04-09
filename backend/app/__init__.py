from flask import Flask

from app.adapters.input.routes import register_routes
from app.config.settings import settings
from app.middleware.cors import configure_cors


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=settings.secret_key,
        JSON_SORT_KEYS=False,
    )

    configure_cors(app)
    register_routes(app)
    return app
