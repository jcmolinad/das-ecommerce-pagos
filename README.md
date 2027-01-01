# Servicio de pagos · E-commerce

Repositorio de laboratorio del **Diplomado en Arquitectura de Software**, Curso 5: *Prácticas Avanzadas de Implementación*.

Es el microservicio de **pagos** de una tienda en línea (catálogo + pagos), el mismo caso del trabajo individual final. Lo usaremos en las 4 clases del curso:

| Clase | Qué le agregamos |
| --- | --- |
| 1. Integración y entrega continua | Flujo de trabajo con Git y un pipeline de CI en GitHub Actions |
| 2. Despliegue automatizado | Imagen Docker y estrategias Blue-Green y Canary |
| 3. Prácticas DevOps | Métricas, monitoreo y seguridad en el pipeline |
| 4. Resolución de problemas | Incidentes sembrados, rollback y postmortem |

## Arquitectura

El servicio sigue una **arquitectura hexagonal** (puertos y adaptadores): el dominio no conoce la API, la base de datos ni la pasarela de pago. Por eso cada pieza se puede probar por separado en el pipeline.

```mermaid
flowchart LR
    Cliente([Tienda web]) -->|HTTP| API[Adaptador de entrada<br/>API REST · FastAPI]
    API --> SVC[Caso de uso<br/>ServicioDePagos]
    SVC --> DOM[Dominio<br/>Pago y sus reglas]
    SVC -->|puerto PasarelaDePago| PAS[Adaptador<br/>Pasarela simulada]
    SVC -->|puerto RepositorioDePagos| REP[Adaptador<br/>Repositorio en memoria]
```

| Carpeta | Capa | Conceptos del diplomado |
| --- | --- | --- |
| `app/domain` | Dominio y puertos | Entidades, reglas de negocio, inversión de dependencias (SOLID) |
| `app/application` | Caso de uso | Inyección de dependencias |
| `app/adapters` | Adaptadores de salida | Patrón Adapter, sustitución por dobles de prueba |
| `app/api` | Adaptador de entrada | API REST |
| `tests` | Pruebas | Pirámide de pruebas: unitarias, de servicio y de API |
| `docs/adr` | Decisiones | Registros de decisiones de arquitectura (ADR) |

## Cómo ejecutarlo

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    · macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -v                              # 15 pruebas
uvicorn app.api.main:app --reload      # API en http://127.0.0.1:8000/docs
```

## Laboratorios de la Clase 1

1. [Laboratorio 1: del fork al primer pull request](docs/laboratorio-1.md)
2. [Laboratorio 2: primer pipeline en GitHub Actions](docs/laboratorio-2.md)
3. [Errores frecuentes y cómo resolverlos](docs/errores-frecuentes.md)

La solución del laboratorio 2 está en la rama `solucion-clase1`. Inténtalo primero.

## Laboratorios de la Clase 2

3. [Laboratorio 3: empaquetar en el pipeline](docs/laboratorio-3.md) (imagen Docker en GitHub Container Registry)
4. [Laboratorio 4: Blue-Green y Canary en vivo](docs/laboratorio-4.md) (en GitHub Codespaces, sin instalar nada)

| Carpeta | Para qué |
| --- | --- |
| `despliegue/` | `docker compose` con blue, green y un balanceador nginx; scripts para mover el tráfico |
| `k8s/` | Manifiestos de Kubernetes de referencia: rolling update y Blue-Green |
| `.devcontainer/` | Configuración del Codespace (Python y Docker listos) |

La solución del laboratorio 3 está en la rama `solucion-clase2`.
