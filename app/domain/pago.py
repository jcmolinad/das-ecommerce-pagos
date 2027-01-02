"""Dominio: el concepto de Pago y sus reglas de negocio.

No depende de ningún framework ni de la base de datos (arquitectura hexagonal).
"""
from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from uuid import uuid4

MONEDAS_ACEPTADAS = {"CLP", "USD"}
MONTO_MAXIMO = Decimal("5000000")


class EstadoPago(str, Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    RECHAZADO = "RECHAZADO"


class PagoInvalido(ValueError):
    """El pago no cumple una regla de negocio."""


@dataclass
class Pago:
    pedido_id: str
    monto: Decimal
    moneda: str = "CLP"
    id: str = field(default_factory=lambda: str(uuid4()))
    estado: EstadoPago = EstadoPago.PENDIENTE

    def __post_init__(self) -> None:
        self.monto = Decimal(str(self.monto))
        if not self.pedido_id:
            raise PagoInvalido("El pago debe asociarse a un pedido")
        if self.monto <= 0:
            raise PagoInvalido("El monto debe ser mayor que cero")
        if self.monto > MONTO_MAXIMO:
            raise PagoInvalido("El monto supera el máximo permitido por transacción")
        if self.moneda not in MONEDAS_ACEPTADAS:
            raise PagoInvalido(f"Moneda no aceptada: {self.moneda}")

    def aprobar(self) -> None:
        self._exigir_pendiente()
        self.estado = EstadoPago.APROBADO

    def rechazar(self) -> None:
        self._exigir_pendiente()
        self.estado = EstadoPago.RECHAZADO

    def _exigir_pendiente(self) -> None:
        if self.estado is not EstadoPago.PENDIENTE:
            raise PagoInvalido("Solo un pago pendiente puede cambiar de estado")
