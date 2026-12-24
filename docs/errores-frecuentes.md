# Errores frecuentes

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| `Permission denied` o 403 al hacer push | Estás empujando al repositorio del curso, no a tu fork | `git remote -v` debe mostrar tu usuario; vuelve a clonar desde tu fork |
| VS Code pide usuario y contraseña | GitHub ya no acepta contraseña por terminal | Inicia sesión desde VS Code (*Accounts → Sign in with GitHub*) |
| `Please tell me who you are` | Falta configurar la identidad de Git | `git config --global user.name` y `user.email` |
| `error: src refspec main does not match any` | Tu rama tiene otro nombre | `git branch` para ver el nombre correcto |
| El workflow no aparece en Actions | El archivo no está en `.github/workflows/` o no termina en `.yml` | Revisa la ruta exacta |
| `yaml: line N: mapping values are not allowed` | Indentación incorrecta en el YAML | Usa 2 espacios, nunca tabulaciones |
| `ModuleNotFoundError: No module named 'app'` | Ejecutaste `pytest` fuera de la raíz del repositorio | Ejecuta `pytest` desde la carpeta del proyecto |
| `pip` no se reconoce en Windows | Python no está en el PATH | Usa `py -m pip install -r requirements.txt` |
