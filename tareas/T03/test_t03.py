"""Pruebas de T03."""
from pathlib import Path
import sys
import unittest

import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from correccion import Caso, criterio


class Pruebas(Caso):
    ruta = Path(__file__).with_name("entrega.py")

    @criterio(30)
    def test_dispersion(self):
        """Varianza muestral por motor."""
        datos = pl.DataFrame({"motor": ["y", "x", "x", "y", "x"], "ms": [6, 3, 5, 10, 1]})
        self.tabla(self.entrega.dispersion(datos), "motor n var_ms2", [("x", 3, 4.), ("y", 2, 8.)])

    @criterio(40)
    def test_cociente(self):
        """Cociente orientado y grados de libertad."""
        tabla = pl.DataFrame({"motor": ["z", "w"], "n": [7, 3], "var_ms2": [6., 15.]})
        for a, b, f, grados in [("z", "w", 0.4, (6, 2)), ("w", "z", 2.5, (2, 6))]:
            salida = self.entrega.cociente(tabla, a, b)
            self.assertIsInstance(salida, tuple)
            valor, gn, gd = salida
            self.assertAlmostEqual(valor, f)
            self.assertEqual((gn, gd), grados)

    @criterio(30)
    def test_en_cola_superior(self):
        """Posición respecto del cuantil superior."""
        for valor, limite, esperado in [(3.5, 3.49, True), (4, 4, False), (3.5, 5, False)]:
            self.assertIs(self.entrega.en_cola_superior(valor, limite), esperado)


if __name__ == "__main__":
    unittest.main()
