"""Pruebas de T05."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(30)
    def test_emparejar(self):
        """Ahorro por proyecto."""
        datos = pl.DataFrame({"proyecto": ["b", "a", "b", "a"], "version": ["nueva", "base", "base", "nueva"],
                              "ms": [15, 30, 10, 22]})
        for tabla in [datos, datos.reverse()]:
            self.tabla(self.entrega.emparejar(tabla), "proyecto ahorro_ms", [("a", 8.), ("b", -5.)])

    @criterio(40)
    def test_intervalo(self):
        """Intervalo bilateral del ahorro medio."""
        from math import sqrt
        pares = pl.DataFrame({"proyecto": ["a", "b", "c"], "ahorro_ms": [-2, 2, 6]})
        for t in [1., 2.5]:
            limites = self.entrega.intervalo(pares, t)
            self.assertIsInstance(limites, tuple)
            li, ls = limites
            self.assertAlmostEqual(li, 2 - t * 4 / sqrt(3))
            self.assertAlmostEqual(ls, 2 + t * 4 / sqrt(3))
        iguales = pares.with_columns(pl.lit(2).alias("ahorro_ms"))
        self.assertEqual(self.entrega.intervalo(iguales, 3), (2, 2))

    @criterio(30)
    def test_evaluar(self):
        """Conclusión respecto de una meta estricta."""
        for limites, meta, etiqueta in [((1, 5), 0, "supera"), ((1, 5), 1, "inconcluso"),
                                       ((1, 5), 3, "inconcluso"), ((1, 5), 5, "no_supera"),
                                       ((-4, -1), 2, "no_supera")]:
            self.assertEqual(self.entrega.evaluar(limites, meta), etiqueta)


if __name__ == "__main__":
    unittest.main()
