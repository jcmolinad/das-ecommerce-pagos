# Laboratorio 4 · Blue-Green y Canary en vivo (25 min)

**Resultado esperado:** mover el tráfico entre dos versiones del servicio sin detenerlo, liberar una versión nueva a un 10 % de los usuarios y hacer rollback en segundos.

## Cómo está armado
```
                 ┌──────────────┐
  curl :8080 ──▶ │  balanceador │ ──▶ pagos-blue   (versión 1.0.0, estable)
                 │    nginx     │ ──▶ pagos-green  (versión 2.0.0, nueva)
                 └──────────────┘
```
`despliegue/desplegar.sh` reescribe la configuración de nginx y la recarga **sin cortar el servicio**. `despliegue/observar.sh` envía solicitudes y cuenta qué versión respondió.

## 0. Abrir el Codespace (hazlo en la pausa)
En el **repositorio del curso** (no hace falta tu fork): botón verde **Code → Codespaces → Create codespace on main**. Tarda 1 a 2 minutos y trae Docker listo. Es gratis con tu cuenta personal de GitHub.

## Pasos
Todos los comandos se ejecutan en la terminal del Codespace:

1. **Levantar las dos versiones:**
   ```bash
   cd despliegue
   docker compose up -d --build
   ./observar.sh 20
   ```
   Todo responde **blue**: es la versión en producción.
2. **Blue-Green: cambio completo a la versión nueva.**
   ```bash
   ./desplegar.sh green
   ./observar.sh 20
   ```
   El 100 % ahora responde **green**. Blue sigue encendido, listo para volver.
3. **Rollback en segundos.**
   ```bash
   ./desplegar.sh rollback
   ./observar.sh 20
   ```
4. **Canary: solo el 10 % a la versión nueva.**
   ```bash
   ./desplegar.sh canary 10
   ./observar.sh 100
   ```
   Verás cerca de 90 respuestas blue y 10 green. Prueba también `canary 50`.
5. **Un canary que sale mal.** Simula que la versión nueva tiene un defecto:
   ```bash
   SIMULAR_FALLA=true docker compose up -d pagos-green
   ./desplegar.sh canary 10
   ./observar.sh 100
   ```
   Solo el **10 %** de las solicitudes falla (HTTP 503): el defecto afectó a pocos usuarios. Decide y ejecuta el rollback:
   ```bash
   ./desplegar.sh rollback
   ./observar.sh 20
   ```
6. **Al terminar:** `docker compose down` y cierra el Codespace (menú **Codespaces → Stop current codespace**) para no gastar tu cuota.

> Semáforo en el chat: 🟢 listo · 🟡 tengo dudas · 🔴 estoy bloqueado.

## Para pensar
- ¿Qué costo de infraestructura tiene Blue-Green frente a Canary?
- En el paso 5, ¿qué métrica habrías usado para decidir el rollback de forma automática?
- Si la versión green cambiara el esquema de la base de datos, ¿seguiría funcionando el rollback?

## Lo mismo en Kubernetes
En `k8s/` está la referencia para el trabajo en equipo: `deployment.yaml` (rolling update) y `blue-green/` (dos Deployments y un Service que cambia de color con `kubectl patch`).
