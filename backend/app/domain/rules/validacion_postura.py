from dataclasses import dataclass


@dataclass(slots=True)
class ResultadoPostura:
    es_correcta: bool
    precision: float
    feedback: str


def validar_postura(angulo: float, angulo_minimo: float, angulo_maximo: float) -> ResultadoPostura:
    if angulo_minimo <= angulo <= angulo_maximo:
        return ResultadoPostura(
            es_correcta=True,
            precision=100.0,
            feedback="Postura correcta. Continúa con el ejercicio.",
        )

    distancia = min(abs(angulo - angulo_minimo), abs(angulo - angulo_maximo))
    precision = max(0.0, 100.0 - distancia * 2)
    return ResultadoPostura(
        es_correcta=False,
        precision=round(precision, 2),
        feedback="Corrige la postura para evitar lesiones.",
    )
