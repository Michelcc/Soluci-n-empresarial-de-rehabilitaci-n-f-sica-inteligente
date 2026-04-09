from dataclasses import dataclass


@dataclass(slots=True)
class Ejercicio:
    id: int | None
    nombre: str
    descripcion: str
    zona_corporal: str
    repeticiones_objetivo: int
    angulo_minimo: float
    angulo_maximo: float
