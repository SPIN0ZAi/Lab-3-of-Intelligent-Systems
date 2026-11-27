"""Bloque 2 — que optimicen: las instancias con óptimo conocido."""

import random

import pytest

from ayuda_pr3 import OPTIMO


@pytest.mark.parametrize("ident", sorted(OPTIMO))
def test_alcanza_el_optimo_conocido(entrega, evaluador, ident):
    ev = evaluador(ident, presupuesto=5000)
    entrega["colinas_con_reinicios"](ev, random.Random(0))
    assert ev.mejor_coste == OPTIMO[ident], (
        f"{ident}: {ev.mejor_coste} frente al óptimo {OPTIMO[ident]}")


def test_el_genetico_tambien_calibra(entrega, evaluador):
    ev = evaluador("PR3-M-08p", presupuesto=5000)
    entrega["algoritmo_genetico"](ev, random.Random(0))
    assert ev.mejor_coste == 126, f"el genético se queda en {ev.mejor_coste}"


def test_la_busqueda_local_mejora_el_azar(entrega, evaluador, matriz):
    """Una ascensión de colinas tiene que ser mucho mejor que tirar al azar."""
    from ssii_estacion.recorrido import coste_recorrido, orden_aleatorio
    rnd = random.Random(0)
    m = matriz()
    azar = min(coste_recorrido(m, orden_aleatorio(len(m) - 1, rnd)) for _ in range(200))
    ev = evaluador(presupuesto=200)
    entrega["ascension_colinas"](ev, random.Random(0))
    assert ev.mejor_coste < azar, (
        f"con el mismo presupuesto, colinas da {ev.mejor_coste} y el azar {azar}")


def test_la_curva_no_sube(entrega, evaluador):
    """La curva guarda el MEJOR coste hasta el momento: no puede empeorar."""
    ev = evaluador(presupuesto=3000, ventana=100)
    entrega["colinas_con_reinicios"](ev, random.Random(0))
    assert all(b <= a for a, b in zip(ev.curva, ev.curva[1:])), ev.curva
