"""Caso de uso: procesar un pago.

Recibe sus dependencias por constructor (inyección de dependencias), por eso las
pruebas pueden reemplazar la pasarela real por una falsa.
"""
from decimal import Decimal
from typing import Optional

from app.domain.pago import Pago
from app.domain.puertos import PasarelaDePago, RepositorioDePagos


class ServicioDePagos:
    def __init__(self, pasarela: PasarelaDePago, repositorio: RepositorioDePagos) -> None:
        self._pasarela = pasarela
        self._repositorio = repositorio

    def procesar(self, pedido_id: str, monto: Decimal, moneda: str = "CLP") -> Pago:
        pago = Pago(pedido_id=pedido_id, monto=monto, moneda=moneda)
        if self._pasarela.cobrar(pago):
            pago.aprobar()
        else:
            pago.rechazar()
        self._repositorio.guardar(pago)
        return pago

    def consultar(self, pago_id: str) -> Optional[Pago]:
        return self._repositorio.buscar(pago_id)
