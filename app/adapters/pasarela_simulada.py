"""Adaptador de salida: pasarela de pago simulada.

Aprueba montos de hasta 1.000.000 y rechaza los mayores, para poder demostrar
ambos caminos sin una pasarela real.
"""
from decimal import Decimal

from app.domain.pago import Pago

LIMITE_APROBACION = Decimal("1000000")


class PasarelaSimulada:
    def cobrar(self, pago: Pago) -> bool:
        return pago.monto <= LIMITE_APROBACION
