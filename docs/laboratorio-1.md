# Laboratorio 1 · Del fork al primer pull request (25 min)

**Resultado esperado:** un pull request abierto en tu propio fork.

## Antes de la clase
- Cuenta en GitHub con verificación en dos pasos.
- Git y VS Code instalados (extensión *GitHub Pull Requests*).

## Pasos
1. **Fork.** Entra al repositorio del curso y presiona **Fork**. Se crea una copia en tu cuenta: ahí sí tienes permisos de escritura.
2. **Clonar en VS Code.** En VS Code: `Ctrl+Shift+P` → *Git: Clone* → *Clone from GitHub* → elige tu fork. Acepta iniciar sesión en GitHub si lo pide.
3. **Identidad** (solo la primera vez en el equipo):
   ```bash
   git config --global user.name "Tu Nombre"
   git config --global user.email "tu-correo@ejemplo.cl"
   ```
4. **Ejecutar las pruebas** para confirmar que todo parte en verde:
   ```bash
   pip install -r requirements.txt
   pytest -v
   ```
5. **Rama de trabajo:**
   ```bash
   git switch -c feature/presentacion-tu-nombre
   ```
6. **Cambio pequeño.** Agrega una fila con tu nombre y tu rol actual en `docs/equipo.md`.
7. **Commit y push:**
   ```bash
   git add docs/equipo.md
   git commit -m "docs: agrega presentación de Tu Nombre"
   git push -u origin feature/presentacion-tu-nombre
   ```
8. **Pull request.** En GitHub, presiona *Compare & pull request* y ábrelo hacia `main` **de tu fork**.

> Semáforo en el chat: 🟢 listo · 🟡 tengo dudas · 🔴 estoy bloqueado.

## Para pensar
¿Qué ventaja tiene integrar cambios pequeños por pull request frente a juntar todo al final de la semana?
