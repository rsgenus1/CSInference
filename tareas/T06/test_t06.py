"""Pruebas de T06."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(30)
    def test_umbral(self):
        """Umbral de una alarma unilateral superior."""
        for mu, s, n, a, esperado in [(50., 8., 16, 0.05, 53.2897072539), (10., 3., 9, 0.01, 12.3263478740)]:
            self.assertAlmostEqual(self.entrega.umbral(mu, s, n, a), esperado, places=7)

    @criterio(30)
    def test_potencia(self):
        """Probabilidad de detectar el aumento indicado."""
        for mu in [10., 70.]:
            self.assertAlmostEqual(self.entrega.potencia(mu, 4., 0., 16, 0.05), 0.05)
            self.assertAlmostEqual(self.entrega.potencia(mu, 4., 1.64485362695147, 16, 0.05), 0.5)
            self.assertAlmostEqual(self.entrega.potencia(mu, 4., 2.64485362695147, 16, 0.05), 0.841344746068543)

    @criterio(40)
    def test_planificar(self):
        """Potencia actual y tamaño mínimo por servicio."""
        from statistics import NormalDist
        phi = NormalDist()
        datos = pl.DataFrame({"servicio": ["z", "a", "m"], "mu0": [5., 30., 12.], "sigma": [2., 5., 1.],
                              "delta": [2., 3., 9.], "alpha": [0.05, 0.01, 0.05],
                              "objetivo": [0.8, 0.9, 0.9], "n_actual": [4, 25, 1]})
        self.tabla(self.entrega.planificar(datos), "servicio potencia_actual n_min",
                   [("a", phi.cdf(3 - phi.inv_cdf(0.99)), 37), ("m", phi.cdf(9 - phi.inv_cdf(0.95)), 1),
                    ("z", phi.cdf(2 - phi.inv_cdf(0.95)), 7)])


if __name__ == "__main__":
    unittest.main()
