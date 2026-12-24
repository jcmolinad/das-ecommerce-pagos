# Laboratorio 2 · Primer pipeline en GitHub Actions (30 min)

**Resultado esperado:** un pipeline que ejecuta las pruebas en cada push y pull request, y una rama `main` que no acepta cambios con el pipeline en rojo.

## Conceptos
| Clave YAML | Qué es |
| --- | --- |
| `on:` | **Evento** que dispara el workflow (push, pull_request) |
| `runs-on:` | **Runner**: la máquina virtual que ejecuta el trabajo |
| `jobs:` | **Jobs**: conjuntos de pasos; pueden correr en paralelo |
| `steps:` | **Steps**: acciones del Marketplace (`uses:`) o comandos (`run:`) |

## Pasos
1. Crea el archivo `.github/workflows/ci.yml`:
   ```yaml
   name: CI · servicio de pagos

   on:
     push:
       branches: [main]
     pull_request:

   jobs:
     pruebas:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-python@v5
           with:
             python-version: "3.12"
             cache: pip
         - name: Instalar dependencias
           run: pip install -r requirements.txt
         - name: Ejecutar pruebas
           run: pytest -v
   ```
2. Haz commit y push. Abre la pestaña **Actions** y mira el pipeline correr. Debe quedar en **verde**.
3. **Rómpelo a propósito.** En `app/domain/pago.py` cambia `if self.monto <= 0:` por `if self.monto < 0:`. Haz commit y push: el pipeline queda en **rojo**. Lee el log: ¿qué prueba falló y por qué?
4. **Arréglalo** volviendo al código original. El pipeline vuelve a **verde**.
5. **Pruebas en paralelo.** Agrega una matriz dentro del job:
   ```yaml
       strategy:
         matrix:
           python-version: ["3.11", "3.12", "3.13"]
   ```
   y usa `python-version: ${{ matrix.python-version }}` en `setup-python`. Ahora corren 3 jobs a la vez.
6. **Protección de rama.** En tu fork: *Settings → Branches → Add branch ruleset* (o *Add rule*) para `main` → *Require status checks to pass* → elige los checks del pipeline. Desde ahora, un pull request con el pipeline en rojo no se puede integrar.

## Extensión (si terminas antes)
Agrega un paso de análisis de dependencias:
```yaml
      - name: Auditoría de dependencias
        run: pip install pip-audit && pip-audit -r requirements.txt
```

## Conexión con las evaluaciones
- **Trabajo final, sección 3:** este pipeline es la fase de integración de tu propuesta.
- **Trabajo en equipo:** el mismo pipeline se expresa en Jenkins en [`docs/jenkins/Jenkinsfile`](jenkins/Jenkinsfile). Compáralos.
