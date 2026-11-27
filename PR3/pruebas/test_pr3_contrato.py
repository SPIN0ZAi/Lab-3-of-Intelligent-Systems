"""Bloque 1 — contrato: permutaciones válidas y presupuesto respetado."""

import random

import pytest

from ssii_estacion.recorrido import coste_recorrido, orden_valido

ALGORITMOS = ["ascension_colinas", "colinas_con_reinicios", "algoritmo_genetico"]


@pytest.mark.parametrize("nombre", ALGORITMOS)
def test_devuelve_una_permutacion_valida(entrega, evaluador, nombre):
    ev = evaluador(presupuesto=2000)
    orden = entrega[nombre](ev, random.Random(0))
    assert orden_valido(orden, ev.n_puntos), f"{nombre} devuelve {orden!r}"


@pytest.mark.parametrize("nombre", ALGORITMOS)
def test_respeta_el_presupuesto(entrega, evaluador, nombre):
    ev = evaluador(presupuesto=500)
    entrega[nombre](ev, random.Random(0))
    assert ev.evaluaciones <= 501, (
        f"{nombre} gastó {ev.evaluaciones} evaluaciones de un presupuesto de 500")


@pytest.mark.parametrize("nombre", ALGORITMOS)
def test_usa_el_evaluador(entrega, evaluador, nombre):
    """Si no se evalúa con ev.coste, no hay contabilidad que comparar."""
    ev = evaluador(presupuesto=2000)
    entrega[nombre](ev, random.Random(0))
    assert ev.evaluaciones > 0, f"{nombre} no ha usado ev.coste ni una vez"
    assert ev.mejor_orden is not None and ev.mejor_coste is not None


def test_el_coste_del_mejor_orden_cuadra(entrega, evaluador, matriz):
    ev = evaluador(presupuesto=2000)
    entrega["colinas_con_reinicios"](ev, random.Random(0))
    assert coste_recorrido(matriz(), ev.mejor_orden) == ev.mejor_coste


def test_cruce_2pcx_produce_permutaciones(entrega):
    from ssii_estacion.recorrido import orden_aleatorio
    rnd = random.Random(0)
    for _ in range(50):
        p1 = orden_aleatorio(10, rnd)
        p2 = orden_aleatorio(10, rnd)
        hijo = entrega["cruce_2pcx"](p1, p2, rnd)
        assert orden_valido(hijo, 10), f"cruce_2pcx({p1}, {p2}) = {hijo}"


def test_cruce_2pcx_conserva_material_de_los_padres(entrega):
    """Un cruce que devolviera siempre una permutación al azar también pasaría
    la prueba anterior: aquí se comprueba que el hijo se parece a sus padres."""
    from ssii_estacion.recorrido import orden_aleatorio
    rnd = random.Random(1)
    parecidos = 0
    for _ in range(30):
        p1 = orden_aleatorio(12, rnd)
        p2 = orden_aleatorio(12, rnd)
        hijo = entrega["cruce_2pcx"](p1, p2, rnd)
        parecidos += sum(a == b for a, b in zip(hijo, p1))
    assert parecidos >= 30, "los hijos no conservan nada de p1"


def test_cruce_2pcx_ejemplo_del_tema_8(entrega):
    """El ejemplo de las transparencias: l = 2, r = 5, tramo p1[2:5] = 1 2 6."""
    hijo = entrega["cruce_2pcx"]([5, 3, 1, 2, 6, 4], [2, 1, 6, 5, 3, 4], random.Random(0),
                                 cortes=(2, 5))
    assert hijo == [5, 3, 2, 1, 6, 4], f"cruce_2pcx da {hijo} en lugar de [5, 3, 2, 1, 6, 4]"


def test_cruce_2pcx_es_2pcx(entrega):
    """Fuera del tramo, el hijo es p1; dentro, los valores de p1 en el orden de p2."""
    from ssii_estacion.recorrido import orden_aleatorio
    rnd = random.Random(2)
    for _ in range(30):
        p1 = orden_aleatorio(12, rnd)
        p2 = orden_aleatorio(12, rnd)
        l, r = sorted(rnd.sample(range(13), 2))
        hijo = entrega["cruce_2pcx"](p1, p2, rnd, cortes=(l, r))
        tramo = set(p1[l:r])
        assert hijo[:l] == p1[:l] and hijo[r:] == p1[r:], (
            f"con cortes=({l}, {r}), fuera del tramo el hijo tiene que ser igual que p1")
        assert hijo[l:r] == [g for g in p2 if g in tramo], (
            f"con cortes=({l}, {r}), el tramo tiene que seguir el orden de p2")
