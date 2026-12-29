# Revisión local y auditoría profunda

Desde Pop!_OS, con Python 3 y las herramientas locales instaladas:

```bash
python3 ~/.agents/skills/idempiere-security-review/scripts/local_review.py /ruta/al/worktree
python3 ~/.agents/skills/idempiere-security-review/scripts/local_review.py /ruta/al/worktree --history
```

La primera ejecución examina el árbol de trabajo (no solo el diff) con Gitleaks y Semgrep, incluidos archivos nuevos visibles. La segunda añade todos los refs Git locales con Gitleaks (no promete revisar todos los refs de GitHub). Se usan reglas locales, no registry ni servicio Semgrep, telemetría y actualización automática deshabilitadas. Los informes temporales se eliminan al terminar; solo se emite herramienta, identificador, ruta y línea, no código ni valores. Salida 0: sin alertas en alcance; 1: alertas que requieren revisión; 2: ejecución incompleta. No equivale a un certificado de seguridad. Se limitan tamaño, profundidad de archivo/decodificación y tiempo; Semgrep respeta exclusiones y puede omitir archivos, y las reglas son deliberadamente focales. Revisar manualmente diccionario/2Packs y lógica de permisos.

El control **no es** un hook ni un paso de Jenkins. Para detectar regresiones nuevas, comparar una revisión de la base y otra del cambio en worktrees limpios (sin copiar secretos ni mezclar estados). Revisar cada alerta antes de aceptarla; no agregar exclusiones indiscriminadas. No se modifican commits, código, permisos, agentes ni configuración de servidores por ejecutar el script.

## Auditoría profunda, por solicitud o revisión periódica autorizada

- Codex Security en escritorio: abrir **This computer → New scan**, seleccionar el checkout y modo (Changes o Deep scan), confirmar alcance y uso en el formulario, iniciar desde allí, revisar resultados en **This computer → Findings**. No configurar un repositorio remoto ni activar monitorización sin autorización. No invocar directamente las skills internas de continuidad del escaneo; requieren contexto del host.
- CodeQL: herramienta opcional en repositorios públicos o privados cuyo uso esté cubierto por la licencia correspondiente. Verificar procedencia, licencia, CLI y packs Java antes de instalar; si no hay licencia o espacio/build disponible, registrar pendiente. Crear la base de análisis en un directorio temporal privado fuera del repo, con el build local real de esa release (Tycho/PDE, JDK correcto); usar consultas Java security-and-quality del pack instalado. Ejecutar sin publicar SARIF; tratar SARIF como sensible. Evitar descargar código de terceros o ejecutar un build no revisado. Guía oficial: https://docs.github.com/en/code-security/codeql-cli.
- Para seguridad semántica, usar la matriz de revisión y pruebas de rol/tenant/transacciones en entorno local. Si la tarea es rutinaria, no activar auditoría profunda ni todos los agentes.


## Instalación reproducible (Linux x86-64)

El instalador de skills no descarga herramientas ni modifica el PATH. Comprueba si ya existen con `command -v gitleaks semgrep codeql`. En una máquina de desarrollo nueva, usa las distribuciones oficiales, verifica los hashes y conserva cualquier instalación existente. Estos ejemplos fijan las versiones probadas; revisar actualizaciones de seguridad antes de adoptarlas.

- Gitleaks: descargar `gitleaks_8.30.1_linux_x64.tar.gz` de [v8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1); comprobar SHA-256 `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`, extraer en temporal e instalar únicamente el ejecutable en `~/.local/bin/gitleaks` si no existe una instalación previa.
- Semgrep: crear un entorno virtual aislado (`python3 -m venv ~/.local/share/idempiere-security/venv`) y ejecutar `~/.local/share/idempiere-security/venv/bin/python -m pip install semgrep==1.190.0`. Enlazar el ejecutable a `~/.local/bin/semgrep` sin reemplazar otro archivo. No es necesario iniciar sesión ni configurar el servicio Semgrep.
- CodeQL Java: sólo si el uso está cubierto por sus términos, descargar `codeql-bundle-java-linux64.tar.zst` de [v2.27.7](https://github.com/github/codeql-action/releases/tag/codeql-bundle-v2.27.7). SHA-256 `9796271edcf3707a876d7c72bd89c15b126bc95d1e0d23997bf2f3283bf7e309`. Extraer en un directorio por versión y enlazar su ejecutable `codeql/codeql` sin sobrescribir otro. Validar la instalación con `codeql version`, `codeql resolve languages` y `codeql resolve packs`. No activar servicios GitHub ni subir resultados.

Estas herramientas se distribuyen por separado conforme a sus propias licencias; el repositorio sólo contiene las reglas propias, guía y scripts de revisión local.

## Versiones comprobadas en el entorno local

- Gitleaks 8.30.1, binario oficial Linux verificado con SHA-256.
- Semgrep 1.190.0, entorno virtual Python aislado, seis reglas locales de revisión.
- CodeQL CLI Java 2.27.7, distribución oficial verificada SHA-256 y pack Java queries instalado. Uso privado únicamente con licencia aplicable; no se habilitó GitHub Code Security.

Pruebas del control local (genéricos, valores ficticios, sin red):

```bash
python3 -m unittest discover -s ~/.agents/skills/idempiere-security-review/tests -v
```

Para un repositorio **público** o con licencia aplicable, CodeQL ofrece también un análisis Java sin compilación; útil como diagnóstico inicial si no se dispone de plataforma objetivo. No sustituye la extracción con el build real ni las pruebas iDempiere. Usar un checkout limpio autorizado, ejecutar `codeql database create ... --language=java --build-mode=none --source-root=...` y después `codeql database analyze ... <java-security-extended.qls> --format=sarifv2.1.0 --output=...` con el suite local que indique `codeql resolve packs`. Restringir hilos/RAM, guardar la base y SARIF de forma privada, no subirlos a GitHub.
