"""Pruebas de T01."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(30)
    def test_resumir(self):
        """Cantidad y mediana por ruta."""
        datos = pl.DataFrame({"ruta": ["z", "a", "z", "a", "a"], "ms": [9, 3, 1, 11, 3]})
        self.tabla(self.entrega.resumir(datos), "ruta n mediana_ms", [("a", 3, 3.0), ("z", 2, 5.0)])

    @criterio(40)
    def test_frecuencias(self):
        """Proporción de solicitudes lentas dentro de cada ruta."""
        datos = pl.DataFrame({"ruta": ["c", "b", "b", "a", "a", "a"], "ms": [3, 8, 7, 7, 1, 1]})
        for umbral, filas in [(7, [("a", 1, 1/3), ("b", 2, 1.0), ("c", 0, 0.0)]),
                              (8, [("a", 0, 0.0), ("b", 1, 0.5), ("c", 0, 0.0)])]:
            self.tabla(self.entrega.frecuencias(datos, umbral), "ruta lentas fraccion", filas)

    @criterio(30)
    def test_graficar(self):
        """Barras por ruta y ejes rotulados."""
        from matplotlib.figure import Figure
        tabla = pl.DataFrame({"ruta": ["api", "web"], "lentas": [3, 1], "fraccion": [0.75, 0.2]})
        fig = self.entrega.graficar(tabla)
        self.assertIsInstance(fig, Figure)
        eje, = fig.axes
        self.assertEqual([t.get_text() for t in eje.get_xticklabels()], ["api", "web"])
        barras = sorted(eje.patches, key=lambda b: b.get_x())
        self.assertEqual(len(barras), 2)
        for b, altura in zip(barras, tabla["fraccion"]):
            self.assertAlmostEqual(b.get_height(), altura)
        self.assertTrue(eje.get_xlabel().strip() and eje.get_ylabel().strip())
        self.assertEqual(tuple(eje.get_ylim()), (0, 1))


if __name__ == "__main__":
    unittest.main()
