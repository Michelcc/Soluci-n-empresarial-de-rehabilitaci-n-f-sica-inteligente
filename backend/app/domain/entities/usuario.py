from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Usuario:
    id: int | None
    nombre: str
    email: str
    password_hash: str
    rol: str = "paciente"
    creado_en: datetime | None = None
