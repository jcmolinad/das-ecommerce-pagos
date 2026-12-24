"""Adaptador de entrada: API REST del microservicio de pagos."""
from decimal import Decimal

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel

from app.adapters.pasarela_simulada import PasarelaSimulada
from app.adapters.repositorio_memoria import RepositorioEnMemoria
from app.application.servicio_pagos import ServicioDePagos
from app.domain.pago import PagoInvalido

app = FastAPI(title="Servicio de pagos · E-commerce", version="1.0.0")

_servicio = ServicioDePagos(PasarelaSimulada(), RepositorioEnMemoria())


def obtener_servicio() -> ServicioDePagos:
    return _servicio


class SolicitudPago(BaseModel):
    pedido_id: str
    monto: Decimal
    moneda: str = "CLP"


class RespuestaPago(BaseModel):
    id: str
    pedido_id: str
    monto: Decimal
    moneda: str
    estado: str


def _a_respuesta(pago) -> RespuestaPago:
    return RespuestaPago(id=pago.id, pedido_id=pago.pedido_id, monto=pago.monto,
                         moneda=pago.moneda, estado=pago.estado.value)


@app.get("/salud")
def salud() -> dict:
    return {"estado": "ok", "servicio": "pagos", "version": app.version}


@app.post("/pagos", response_model=RespuestaPago, status_code=201)
def crear_pago(solicitud: SolicitudPago, servicio: ServicioDePagos = Depends(obtener_servicio)):
    try:
        pago = servicio.procesar(solicitud.pedido_id, solicitud.monto, solicitud.moneda)
    except PagoInvalido as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    return _a_respuesta(pago)


@app.get("/pagos/{pago_id}", response_model=RespuestaPago)
def consultar_pago(pago_id: str, servicio: ServicioDePagos = Depends(obtener_servicio)):
    pago = servicio.consultar(pago_id)
    if pago is None:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
    return _a_respuesta(pago)
