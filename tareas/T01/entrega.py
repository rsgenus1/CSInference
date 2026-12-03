"""¿Qué rutas concentran las esperas largas?."""
from pathlib import Path

import polars as pl
from matplotlib.figure import Figure

DATOS = Path(__file__).with_name("datos.csv")


def resumir(datos: pl.DataFrame) -> pl.DataFrame:
    """Cantidad y mediana por ruta."""
    raise NotImplementedError("Completa resumir.")


def frecuencias(datos: pl.DataFrame, umbral: float) -> pl.DataFrame:
    """Proporción de solicitudes lentas dentro de cada ruta."""
    raise NotImplementedError("Completa frecuencias.")


def graficar(tabla: pl.DataFrame) -> Figure:
    """Barras por ruta y ejes rotulados."""
    raise NotImplementedError("Completa graficar.")


if __name__ == "__main__":
    datos = pl.read_csv(DATOS)
    print(resumir(datos))
    tabla = frecuencias(datos, 200)
    print(tabla)
    salida = DATOS.parent / "resultados"
    salida.mkdir(exist_ok=True)
    graficar(tabla).savefig(salida / "frecuencias.png", bbox_inches="tight")
