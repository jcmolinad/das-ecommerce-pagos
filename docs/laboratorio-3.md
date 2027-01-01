# Laboratorio 3 · Empaquetar en el pipeline (25 min)

**Resultado esperado:** cuando un cambio llega a `main` con las pruebas en verde, el pipeline construye la imagen Docker del servicio de pagos y la publica en **GitHub Container Registry** con el SHA del commit como versión.

Idea clave: **construir una vez, desplegar muchas**. La misma imagen, identificada por su versión, viaja a staging y a producción. Si algo falla, se vuelve a la imagen anterior.

## Punto de partida
Tu fork con el pipeline del laboratorio 2 en verde. Si no lo terminaste, copia `.github/workflows/ci.yml` desde la rama `solucion-clase1`.

## Pasos
1. **Rama nueva** desde `main` actualizado:
   ```bash
   git switch main
   git pull
   git switch -c feature/imagen-docker
   ```
2. **Permisos del workflow.** En `.github/workflows/ci.yml`, justo debajo del bloque `on:`, agrega:
   ```yaml
   permissions:
     contents: read
     packages: write
   ```
3. **Nuevo job `imagen`** al final del archivo, al mismo nivel que `pruebas` (2 espacios desde el margen):
   ```yaml
     imagen:
       needs: pruebas
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4
         - name: Nombre de la imagen en minúsculas
           run: echo "IMAGEN=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_ENV"
         - uses: docker/setup-buildx-action@v4
         - uses: docker/login-action@v4
           if: github.event_name == 'push'
           with:
             registry: ghcr.io
             username: ${{ github.actor }}
             password: ${{ secrets.GITHUB_TOKEN }}
         - uses: docker/build-push-action@v7
           with:
             context: .
             push: ${{ github.event_name == 'push' }}
             tags: |
               ${{ env.IMAGEN }}:${{ github.sha }}
               ${{ env.IMAGEN }}:latest
   ```
4. **Commit, push y pull request** hacia `main` **de tu fork**:
   ```bash
   git add .github/workflows/ci.yml
   git commit -m "ci: construye y publica la imagen Docker"
   git push -u origin feature/imagen-docker
   ```
   En el PR verás el job **imagen** esperando a **pruebas** (`needs`). En un PR la imagen se **construye pero no se publica**: así se valida el Dockerfile sin ensuciar el registro.
5. **Integra el PR.** El push a `main` vuelve a correr el pipeline y ahora sí **publica** la imagen.
6. **Encuentra tu imagen:** en tu perfil de GitHub, pestaña **Packages** → `das-ecommerce-pagos`. Verás dos etiquetas: el SHA del commit y `latest`.

> Semáforo en el chat: 🟢 listo · 🟡 tengo dudas · 🔴 estoy bloqueado.

## Para pensar
¿Por qué conviene desplegar la imagen etiquetada con el SHA y no `latest`? Pista: piensa en qué versión vuelves cuando haces rollback.
