"""Pruebas de T04."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(30)
    def test_por_turno(self):
        """Conteos y exposición por turno."""
        datos = pl.DataFrame({"turno": ["b", "a", "b"], "minutos": [2., 5., 0.5], "trabajos": [2, 3, 0]})
        self.tabla(self.entrega.por_turno(datos), "turno trabajos minutos", [("a", 3, 5.), ("b", 2, 2.5)])

    @criterio(40)
    def test_tasa(self):
        """Estimación de la tasa común."""
        datos = pl.DataFrame({"turno": ["a", "b"], "minutos": [0.5, 4.5], "trabajos": [2, 1]})
        self.assertAlmostEqual(self.entrega.tasa(datos), 0.6)
        self.assertAlmostEqual(self.entrega.tasa(datos.with_columns(pl.lit(0).alias("trabajos"))), 0)

    @criterio(30)
    def test_log_razon(self):
        """Diferencia orientada de log-verosimilitudes."""
        from math import log
        datos = pl.DataFrame({"turno": ["a", "b"], "minutos": [2., 4.], "trabajos": [0, 3]})
        valor = 3 * log(2) - 6
        self.assertAlmostEqual(self.entrega.log_razon(datos, 2., 1.), valor)
        self.assertAlmostEqual(self.entrega.log_razon(datos, 1., 2.), -valor)
        self.assertAlmostEqual(self.entrega.log_razon(datos, 0.75, 0.75), 0.)
        self.assertAlmostEqual(self.entrega.log_razon(datos.head(1), 2., 0.5), -3.)


if __name__ == "__main__":
    unittest.main()
