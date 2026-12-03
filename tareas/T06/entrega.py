"""¿Qué degradación detectará la alarma?."""
from pathlib import Path

import polars as pl

DATOS = Path(__file__).with_name("datos.csv")


def umbral(mu0: float, sigma: float, n: int, alpha: float) -> float:
    """Umbral de una alarma unilateral superior."""
    raise NotImplementedError("Completa umbral.")


def potencia(mu0: float, sigma: float, delta: float, n: int, alpha: float) -> float:
    """Probabilidad de detectar el aumento indicado."""
    raise NotImplementedError("Completa potencia.")


def planificar(datos: pl.DataFrame) -> pl.DataFrame:
    """Potencia actual y tamaño mínimo por servicio."""
    raise NotImplementedError("Completa planificar.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    print(planificar(datos))
    fila = datos.row(0, named=True)
    print("Umbral del primer servicio (ms):", umbral(fila["mu0"], fila["sigma"], fila["n_actual"], fila["alpha"]))
