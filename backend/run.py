from app.main import app
from app.config.settings import settings


if __name__ == "__main__":
    app.run(host=settings.host, port=settings.port, debug=settings.debug)
