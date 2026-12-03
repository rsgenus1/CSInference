"""¿Qué motor entrega tiempos más estables?."""
from pathlib import Path

import polars as pl

DATOS = Path(__file__).with_name("datos.csv")


def dispersion(datos: pl.DataFrame) -> pl.DataFrame:
    """Varianza muestral por motor."""
    raise NotImplementedError("Completa dispersion.")


def cociente(tabla: pl.DataFrame, numerador: str, denominador: str) -> tuple[float, int, int]:
    """Cociente orientado y grados de libertad."""
    raise NotImplementedError("Completa cociente.")


def en_cola_superior(f: float, cuantil: float) -> bool:
    """Posición respecto del cuantil superior."""
    raise NotImplementedError("Completa en_cola_superior.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    tabla = dispersion(datos)
    print(tabla)
    f, gn, gd = cociente(tabla, "atlas", "bruma")
    print("F y grados de libertad:", f, gn, gd)
    print("¿Sobre el percentil 95?", en_cola_superior(f, 3.9715))
