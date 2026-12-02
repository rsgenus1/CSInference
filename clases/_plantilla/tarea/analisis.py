"""Punto de partida para explorar las latencias del registro ficticio."""

from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl


def main():
    carpeta = Path(__file__).resolve().parent
    datos = pl.read_csv(carpeta / "datos" / "solicitudes.csv")
    resumen = datos.group_by("ruta").agg(pl.len().alias("solicitudes")).sort("ruta")
    print(resumen)

    figura, eje = plt.subplots(figsize=(7, 3.6), layout="constrained")
    eje.scatter(datos["id"].to_list(), datos["latencia_ms"].to_list(),
                color="#343434", label="Solicitud observada")
    eje.axhline(100, color="#aa2029", linestyle="--", label="Umbral de 100 ms")
    eje.set(xlabel="Identificador de solicitud", ylabel="Latencia (ms)",
            xticks=datos["id"].to_list())
    eje.legend(frameon=False)

    destino = carpeta / "resultados" / "latencias.png"
    destino.parent.mkdir(exist_ok=True)
    figura.savefig(destino, dpi=160)
    plt.close(figura)
    print(f"Gráfico guardado en {destino}")


if __name__ == "__main__":
    main()
