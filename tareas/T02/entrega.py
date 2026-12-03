"""¿Cuánto varía el promedio de dos ejecuciones?."""
from pathlib import Path

import polars as pl
from matplotlib.figure import Figure

DATOS = Path(__file__).with_name("datos.csv")


def distribucion(datos: pl.DataFrame) -> pl.DataFrame:
    """Distribución exacta de la media de dos extracciones."""
    raise NotImplementedError("Completa distribucion.")


def error_estandar(datos: pl.DataFrame, n: int) -> float:
    """Error estándar de la media de n ejecuciones."""
    raise NotImplementedError("Completa error_estandar.")


def graficar(tabla: pl.DataFrame) -> Figure:
    """Ubicación y altura de las masas de probabilidad."""
    raise NotImplementedError("Completa graficar.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    tabla = distribucion(datos)
    print(tabla)
    print("Error estándar para dos ejecuciones (ms):", error_estandar(datos, 2))
    salida = DATOS.parent / "resultados"
    salida.mkdir(exist_ok=True)
    graficar(tabla).savefig(salida / "distribucion.png", bbox_inches="tight")
