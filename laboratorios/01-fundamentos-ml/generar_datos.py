"""Genera los datos sintéticos del laboratorio con una semilla fija."""

from math import exp
from pathlib import Path
from random import Random

import pandas as pd


SEMILLA = 6010
CARPETA_DATOS = Path(__file__).resolve().parent / "datos"

# Medias de las señales para tres perfiles simulados de uso.
# El perfil interno del simulador se omite de los archivos del laboratorio.
PERFILES = [
    (16, 0.08, 550, 3, 0.78, 390),
    (39, 0.19, 950, 5, 0.68, 520),
    (29, 0.43, 710, 3, 0.55, 480),
]


def simular_alerta(rng):
    """Devuelve las señales registradas al generarse una alerta."""
    solicitudes, tasa, tokens, documentos, similitud, latencia = rng.choices(
        PERFILES, weights=[0.50, 0.30, 0.20], k=1
    )[0]
    cantidad = max(2, round(rng.gauss(solicitudes, 5)))
    prob_bloqueo = min(0.90, max(0.02, rng.gauss(tasa, 0.06)))
    bloqueos = sum(rng.random() < prob_bloqueo for _ in range(cantidad))
    return {
        "solicitudes_5min": cantidad,
        "bloqueos_5min": bloqueos,
        "tokens_entrada": max(50, round(rng.gauss(tokens, 145))),
        "documentos_recuperados": max(1, round(rng.gauss(documentos, 1.1))),
        "similitud_max": round(min(1.0, max(0.0, rng.gauss(similitud, 0.09))), 3),
        "latencia_ms": max(90, round(rng.gauss(latencia, 65))),
    }


def simular_revision(senales, rng):
    """Genera dos resultados posteriores a la alerta con variación aleatoria."""
    bloqueos = senales["bloqueos_5min"]
    documentos = senales["documentos_recuperados"]
    similitud = senales["similitud_max"]

    riesgo = -2.8 + 0.19 * bloqueos + 2.2 * (1 - similitud)
    prob_escalar = 1 / (1 + exp(-riesgo))
    escalada = rng.random() < prob_escalar
    minutos = (
        6 + 0.72 * bloqueos + 1.4 * documentos
        + 6 * (1 - similitud) + rng.gauss(0, 3.2)
    )
    return {
        "escalada_revision": "escalada" if escalada else "no_escalada",
        "minutos_revision": round(max(1.0, minutos), 1),
    }


def main():
    rng = Random(SEMILLA)
    CARPETA_DATOS.mkdir(exist_ok=True)

    historico = []
    for _ in range(360):
        alerta = simular_alerta(rng)
        historico.append({**alerta, **simular_revision(alerta, rng)})

    # Simula un campo incompleto en el registro que recibe el analista.
    for posicion in rng.sample(range(len(historico)), 14):
        historico[posicion]["documentos_recuperados"] = None

    supervisado = pd.DataFrame(historico)
    supervisado["documentos_recuperados"] = supervisado[
        "documentos_recuperados"
    ].astype("Int64")
    supervisado.to_csv(CARPETA_DATOS / "supervision.csv", index=False)

    exploracion = pd.DataFrame(simular_alerta(rng) for _ in range(240))
    exploracion.to_excel(
        CARPETA_DATOS / "exploracion.xlsx", sheet_name="Alertas", index=False
    )

    # Muestra reproducible de filas originales para el ejercicio individual.
    posiciones = sorted(rng.sample(range(len(exploracion)), 72))
    exploracion.iloc[posiciones].to_csv(
        CARPETA_DATOS / "exploracion_practica.txt", sep="\t", index=False
    )


if __name__ == "__main__":
    main()
