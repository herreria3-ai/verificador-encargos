# Reglas para el agente

Este repo es una herramienta de verificación. Su valor está en que se pueda
confiar en su salida, así que las reglas son estrictas.

## Prohibido

- Fusionar PRs, hacer push a `main` o etiquetar releases.
- Añadir dependencias. Solo librería estándar (Python 3.11+).
- Tocar `tests/`: son la especificación. Si un test te parece mal, abre un issue
  y explica por qué; no lo cambies para que pase.
- Escribir, borrar o mover nada fuera del directorio temporal que crea la propia
  herramienta.
- Cualquier acceso a brokers, credenciales, `.env` o ejecución de operaciones.
- Silenciar fallos: ni `except: pass`, ni `--exit-zero`, ni reintentos que
  conviertan un rojo en verde.

## Forma de trabajo

- Un PR por módulo, pequeño y con su issue detrás.
- Primero los tests en verde en local (`python -m unittest discover -s tests`),
  después el PR.
- Si algo del contrato no se puede cumplir, dilo en el PR con el motivo; no
  inventes una API distinta.
- Los mensajes que empiezan por «Hecho:» son los que resumen una tarea cerrada.

## Estilo

- Español en comentarios y documentos; nombres de código en inglés o español,
  pero coherentes con el módulo.
- Cifras exactas, sin redondeos que oculten diferencias.
