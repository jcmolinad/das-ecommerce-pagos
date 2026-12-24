"""Adaptador de salida: repositorio en memoria (reemplazable por una base de datos)."""
from typing import Dict, Optional

from app.domain.pago import Pago


class RepositorioEnMemoria:
    def __init__(self) -> None:
        self._pagos: Dict[str, Pago] = {}

    def guardar(self, pago: Pago) -> None:
        self._pagos[pago.id] = pago

    def buscar(self, pago_id: str) -> Optional[Pago]:
        return self._pagos.get(pago_id)
