"""Carga una entrega y calcula un puntaje independiente para cada función."""
import argparse
from contextlib import redirect_stdout
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
import io
import json
from pathlib import Path
import sys
import unittest

import matplotlib
import polars as pl

matplotlib.use("Agg")


@lru_cache
def cargar(ruta):
    spec = spec_from_file_location("_entrega_estudiante", ruta)
    if spec is None or spec.loader is None:
        raise ValueError(f"Se esperaba un archivo Python en {ruta}")
    entrega = module_from_spec(spec)
    spec.loader.exec_module(entrega)
    return entrega


def criterio(puntos):
    def registrar(prueba):
        prueba.puntos = puntos
        return prueba
    return registrar


class Caso(unittest.TestCase):
    @property
    def entrega(self):
        return cargar(self.ruta)

    def tabla(self, resultado, columnas, filas):
        self.assertIsInstance(resultado, pl.DataFrame)
        self.assertEqual(resultado.columns, columnas.split())
        self.assertEqual(resultado.height, len(filas))
        for actual, esperada in zip(resultado.iter_rows(), filas):
            for valor, objetivo in zip(actual, esperada):
                if isinstance(objetivo, float):
                    self.assertAlmostEqual(valor, objetivo, places=7)
                else:
                    self.assertIsInstance(valor, type(objetivo))
                    self.assertEqual(valor, objetivo)


def calificar(clase):
    parser = argparse.ArgumentParser(description="Califica una entrega sobre 100 puntos.")
    parser.add_argument("entrega", type=Path, default=clase.ruta, nargs="?")
    parser.add_argument("--json", action="store_true", help="Emite el puntaje y el detalle en JSON.")
    args = parser.parse_args()
    clase.ruta = args.entrega.resolve()
    criterios = []
    for caso in unittest.defaultTestLoader.loadTestsFromTestCase(clase):
        metodo = getattr(caso, caso._testMethodName)
        resultado = unittest.TestResult()
        with redirect_stdout(io.StringIO()):
            caso.run(resultado)
        correcto = resultado.wasSuccessful() and not resultado.skipped
        fallos = resultado.errors + resultado.failures
        detalle = fallos[0][1].strip().splitlines()[-1] if fallos else ""
        criterios.append(dict(criterio=metodo.__doc__, maximo=metodo.puntos,
                              puntos=metodo.puntos if correcto else 0, detalle=detalle))
    total = sum(c["puntos"] for c in criterios)
    maximo = sum(c["maximo"] for c in criterios)
    if maximo != 100:
        raise ValueError("La pauta debe sumar 100 puntos.")
    if args.json:
        print(json.dumps(dict(puntos=total, maximo=maximo, criterios=criterios), ensure_ascii=False))
    else:
        for c in criterios:
            print(f'{c["puntos"]:2}/{c["maximo"]}  {c["criterio"]}')
            if c["detalle"]:
                print("       " + c["detalle"])
        print(f"Total: {total}/100")
    return 0 if total == 100 else 1
