from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "rehabilitacion-system")
    environment: str = os.getenv("APP_ENV", "development")
    debug: bool = os.getenv("APP_DEBUG", "true").lower() == "true"
    host: str = os.getenv("APP_HOST", "127.0.0.1")
    port: int = int(os.getenv("APP_PORT", "5000"))
    secret_key: str = os.getenv("SECRET_KEY", "cambia-esta-clave")
    jwt_expiration_minutes: int = int(os.getenv("JWT_EXP_MINUTES", "60"))
    mysql_host: str = os.getenv("MYSQL_HOST", "localhost")
    mysql_port: int = int(os.getenv("MYSQL_PORT", "3306"))
    mysql_user: str = os.getenv("MYSQL_USER", "root")
    mysql_password: str = os.getenv("MYSQL_PASSWORD", "")
    mysql_database: str = os.getenv("MYSQL_DATABASE", "rehabilitacion_db")
    ai_service_url: str = os.getenv("AI_SERVICE_URL", "http://127.0.0.1:5050/api/ai")


settings = Settings()
