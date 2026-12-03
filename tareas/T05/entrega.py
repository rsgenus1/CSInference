"""¿Cuánto tiempo ahorra la nueva versión?."""
from pathlib import Path

import polars as pl

DATOS = Path(__file__).with_name("datos.csv")


def emparejar(datos: pl.DataFrame) -> pl.DataFrame:
    """Ahorro por proyecto."""
    raise NotImplementedError("Completa emparejar.")


def intervalo(pares: pl.DataFrame, t_critico: float) -> tuple[float, float]:
    """Intervalo bilateral del ahorro medio."""
    raise NotImplementedError("Completa intervalo.")


def evaluar(limites: tuple[float, float], meta_ms: float) -> str:
    """Conclusión respecto de una meta estricta."""
    raise NotImplementedError("Completa evaluar.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    pares = emparejar(datos)
    print(pares)
    limites = intervalo(pares, 2.446912)
    print("IC del 95 % para el ahorro medio (ms):", limites)
    print("Meta de 2 ms:", evaluar(limites, 2))
