"""¿A qué tasa llegan trabajos a una cola?."""
from pathlib import Path

import polars as pl

DATOS = Path(__file__).with_name("datos.csv")


def por_turno(datos: pl.DataFrame) -> pl.DataFrame:
    """Conteos y exposición por turno."""
    raise NotImplementedError("Completa por_turno.")


def tasa(datos: pl.DataFrame) -> float:
    """Estimación de la tasa común."""
    raise NotImplementedError("Completa tasa.")


def log_razon(datos: pl.DataFrame, candidata: float, referencia: float) -> float:
    """Diferencia orientada de log-verosimilitudes."""
    raise NotImplementedError("Completa log_razon.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    print(por_turno(datos))
    print("Tasa conjunta (trabajos por minuto):", tasa(datos))
    print("Log-razón para 1,2 frente a 1,5:", log_razon(datos, 1.2, 1.5))
