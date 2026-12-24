"""Puertos: contratos que el dominio necesita del mundo exterior.

Los adaptadores (pasarela real, pasarela simulada, base de datos) implementan
estos contratos. Así el servicio se puede probar sin servicios externos.
"""
from typing import Optional, Protocol

from app.domain.pago import Pago


class PasarelaDePago(Protocol):
    def cobrar(self, pago: Pago) -> bool:
        """Devuelve True si la pasarela aprobó el cobro."""


class RepositorioDePagos(Protocol):
    def guardar(self, pago: Pago) -> None: ...

    def buscar(self, pago_id: str) -> Optional[Pago]: ...
