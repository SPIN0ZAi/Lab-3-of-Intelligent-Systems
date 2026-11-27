"""Configuración de las pruebas públicas de la PR3.

    python3 -m pytest PR3/pruebas -q
    SSII_ENTREGA=ruta/al/cuaderno.ipynb python3 -m pytest PR3/pruebas -q
"""

import os
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from ssii_estacion.entrega import FUNCIONES_PR3, cargar_entrega   # noqa: E402
from ssii_estacion.recorrido import Evaluador, cargar_matriz      # noqa: E402

ENTREGA_POR_DEFECTO = RAIZ / "PR3" / "Lab3_26-27_ES.ipynb"
MATRICES = RAIZ / "catalogo" / "pr3" / "referencia"


@pytest.fixture(scope="session")
def entrega():
    ruta = os.environ.get("SSII_ENTREGA") or ENTREGA_POR_DEFECTO
    return cargar_entrega(ruta, funciones=FUNCIONES_PR3)


@pytest.fixture(scope="session")
def matriz():
    def cargar(ident="PR3-M-08p"):
        return cargar_matriz(MATRICES / f"{ident}.distancias.json")[1]
    return cargar


@pytest.fixture
def evaluador(matriz):
    def crear(ident="PR3-M-08p", presupuesto=5000, **kwargs):
        return Evaluador(matriz(ident), presupuesto=presupuesto, **kwargs)
    return crear
