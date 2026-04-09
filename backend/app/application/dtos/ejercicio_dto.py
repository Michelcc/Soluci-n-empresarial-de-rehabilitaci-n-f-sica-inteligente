from dataclasses import asdict, dataclass

from app.domain.entities.ejercicio import Ejercicio


@dataclass(slots=True)
class EjercicioDTO:
    id: int | None
    nombre: str
    descripcion: str
    zona_corporal: str
    repeticiones_objetivo: int
    angulo_minimo: float
    angulo_maximo: float

    @classmethod
    def from_entity(cls, ejercicio: Ejercicio) -> "EjercicioDTO":
        return cls(**asdict(ejercicio))

    def to_dict(self) -> dict:
        return asdict(self)
