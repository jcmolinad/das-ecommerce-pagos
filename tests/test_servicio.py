"""Pruebas del caso de uso con dobles de prueba.

Gracias a la inyección de dependencias, la pasarela real se reemplaza por una
falsa: la prueba no necesita red ni credenciales.
"""
from decimal import Decimal

from app.adapters.repositorio_memoria import RepositorioEnMemoria
from app.application.servicio_pagos import ServicioDePagos
from app.domain.pago import EstadoPago


class PasarelaFalsa:
    def __init__(self, aprueba: bool) -> None:
        self.aprueba = aprueba
        self.cobros = 0

    def cobrar(self, pago) -> bool:
        self.cobros += 1
        return self.aprueba


def test_aprueba_el_pago_cuando_la_pasarela_acepta():
    servicio = ServicioDePagos(PasarelaFalsa(aprueba=True), RepositorioEnMemoria())
    pago = servicio.procesar("PED-10", Decimal("25000"))
    assert pago.estado is EstadoPago.APROBADO


def test_rechaza_el_pago_cuando_la_pasarela_declina():
    servicio = ServicioDePagos(PasarelaFalsa(aprueba=False), RepositorioEnMemoria())
    pago = servicio.procesar("PED-11", Decimal("25000"))
    assert pago.estado is EstadoPago.RECHAZADO


def test_el_pago_queda_guardado_y_se_puede_consultar():
    repositorio = RepositorioEnMemoria()
    servicio = ServicioDePagos(PasarelaFalsa(aprueba=True), repositorio)
    pago = servicio.procesar("PED-12", Decimal("9990"))
    assert servicio.consultar(pago.id) is pago


def test_cobra_una_sola_vez_por_pago():
    pasarela = PasarelaFalsa(aprueba=True)
    ServicioDePagos(pasarela, RepositorioEnMemoria()).procesar("PED-13", Decimal("1000"))
    assert pasarela.cobros == 1
