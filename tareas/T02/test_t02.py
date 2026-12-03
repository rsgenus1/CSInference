"""Pruebas de T02."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(40)
    def test_distribucion(self):
        """Distribución exacta de la media de dos extracciones."""
        datos = pl.DataFrame({"perfil": ["p", "q", "r"], "ms": [6, 2, 2]})
        self.tabla(self.entrega.distribucion(datos), "media_ms prob", [(2., 4/9), (4., 4/9), (6., 1/9)])
        self.tabla(self.entrega.distribucion(datos.head(1)), "media_ms prob", [(6., 1.)])

    @criterio(30)
    def test_error_estandar(self):
        """Error estándar de la media de n ejecuciones."""
        datos = pl.DataFrame({"perfil": ["a", "b"], "ms": [2, 10]})
        for n, esperado in [(1, 4), (4, 2), (9, 4/3)]:
            self.assertAlmostEqual(self.entrega.error_estandar(datos, n), esperado)
        self.assertAlmostEqual(self.entrega.error_estandar(datos.head(1), 3), 0)

    @criterio(30)
    def test_graficar(self):
        """Ubicación y altura de las masas de probabilidad."""
        from matplotlib.figure import Figure
        tabla = pl.DataFrame({"media_ms": [2., 5., 11.], "prob": [0.25, 0.5, 0.25]})
        fig = self.entrega.graficar(tabla)
        self.assertIsInstance(fig, Figure)
        eje, = fig.axes
        barras = sorted(eje.patches, key=lambda b: b.get_x() + b.get_width()/2)
        self.assertEqual(len(barras), tabla.height)
        for barra, (x, p) in zip(barras, tabla.iter_rows()):
            self.assertAlmostEqual(barra.get_x() + barra.get_width()/2, x)
            self.assertAlmostEqual(barra.get_height(), p)
        self.assertTrue(eje.get_xlabel().strip() and eje.get_ylabel().strip())


if __name__ == "__main__":
    unittest.main()
