"""Pruebas unitarias del dominio: rápidas y sin dependencias externas."""
from decimal import Decimal

import pytest

from app.domain.pago import EstadoPago, Pago, PagoInvalido


def test_un_pago_nuevo_queda_pendiente():
    pago = Pago(pedido_id="PED-1", monto=Decimal("15990"))
    assert pago.estado is EstadoPago.PENDIENTE


@pytest.mark.parametrize("monto", [0, -100])
def test_rechaza_montos_no_positivos(monto):
    with pytest.raises(PagoInvalido):
        Pago(pedido_id="PED-1", monto=monto)


def test_rechaza_monto_sobre_el_maximo():
    with pytest.raises(PagoInvalido):
        Pago(pedido_id="PED-1", monto=Decimal("5000001"))


def test_rechaza_moneda_no_aceptada():
    with pytest.raises(PagoInvalido):
        Pago(pedido_id="PED-1", monto=100, moneda="EUR")


def test_un_pago_aprobado_no_puede_rechazarse():
    pago = Pago(pedido_id="PED-1", monto=100)
    pago.aprobar()
    with pytest.raises(PagoInvalido):
        pago.rechazar()
