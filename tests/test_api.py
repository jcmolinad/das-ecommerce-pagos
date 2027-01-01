"""Pruebas de integración de la API (adaptador de entrada + servicio + adaptadores)."""
from fastapi.testclient import TestClient

from app.api.main import app

cliente = TestClient(app)


def test_salud_responde_ok():
    respuesta = cliente.get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"


def test_crear_y_consultar_un_pago_aprobado():
    creado = cliente.post("/pagos", json={"pedido_id": "PED-100", "monto": "19990"})
    assert creado.status_code == 201
    assert creado.json()["estado"] == "APROBADO"
    consultado = cliente.get(f"/pagos/{creado.json()['id']}")
    assert consultado.status_code == 200


def test_monto_alto_es_rechazado_por_la_pasarela():
    creado = cliente.post("/pagos", json={"pedido_id": "PED-101", "monto": "2000000"})
    assert creado.json()["estado"] == "RECHAZADO"


def test_monto_invalido_devuelve_422():
    respuesta = cliente.post("/pagos", json={"pedido_id": "PED-102", "monto": "-5"})
    assert respuesta.status_code == 422


def test_pago_inexistente_devuelve_404():
    assert cliente.get("/pagos/no-existe").status_code == 404


def test_salud_informa_version_y_color():
    cuerpo = cliente.get("/salud").json()
    assert {"version", "color"} <= cuerpo.keys()
