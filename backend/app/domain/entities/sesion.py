from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Sesion:
    id: int | None
    usuario_id: int
    ejercicio_id: int
    estado: str
    precision_promedio: float
    feedback: str
    creado_en: datetime | None = None
