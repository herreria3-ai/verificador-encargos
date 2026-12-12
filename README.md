# verificador-encargos

Herramienta que comprueba con datos reales lo que el superagente dice haber hecho.

## Por qué existe

El canal con el superagente ya funciona: escribe en GitHub, un vigía recoge sus
respuestas y llegan traducidas. Lo que sigue haciendo una persona es lo caro:
clonar la rama, ejecutar los tests, medir el presupuesto de líneas y decidir.

El 12/12/2026 quedó demostrado por qué hace falta una máquina en medio. El PR #51
pasaba 319 tests y 12 comprobaciones de CI, y al ejecutarlo sobre el registro real
del agente CFD (3.006 filas, 9 pasadas) devolvía `NO CUADRA` en 7 pasadas porque
la identidad contable se dejaba fuera 10 filas `sin_datos`. Los tests no lo veían
porque el fixture no tenía ninguna.

Un test en verde no es una verificación. Este repo convierte esa frase en código.

## Qué hace

Recibe una referencia a un PR y devuelve un veredicto con cifras:

1. Clona el head del PR en un directorio limpio.
2. Ejecuta los comandos de comprobación que se le den (tests, lint, contraste).
3. Mide el presupuesto de líneas de los ficheros de producción.
4. Junta todo en un veredicto y en un informe markdown.

## Qué no hace, nunca

- No fusiona, no hace push, no comenta en GitHub. Solo lee.
- No toca brokers, credenciales ni ficheros `.env`.
- No ejecuta nada que no le pasen explícitamente como lista de argumentos.
- No escribe en el repo verificado: clona en un directorio temporal y lo borra.

## Contrato de los módulos

`verificador/ejecutar.py`
- `ejecutar(orden: list[str], cwd: Path, timeout: float = 600) -> Resultado`
- `Resultado(rc: int, salida: str, segundos: float)`. `salida` mezcla stdout y
  stderr. Un rc distinto de 0 **no** es una excepción. Un timeout devuelve
  `rc=124`. Una orden inexistente devuelve `rc=127` sin lanzar.

`verificador/clonar.py`
- `clonar(origen: str, ref: str, destino: Path) -> Path`
- `git init` + `remote add` + `fetch --depth 1 origin <ref>` + `checkout FETCH_HEAD`.
- Devuelve `destino`. Si falla, lanza `ErrorClonado` con el stderr de git dentro.
- Acepta cualquier origen que git acepte, incluido `file:///…` en los tests.

`verificador/presupuesto.py`
- `medir(ficheros: list[Path], maximo: int) -> dict`
- Cuenta líneas **no vacías** que no empiecen por `#`.
- Devuelve `{"total": int, "por_fichero": {nombre: int}, "exceso": [nombres],
  "faltan": [nombres], "ok": bool}`. Un fichero que no existe va a `faltan` y
  deja `ok=False`.

`verificador/veredicto.py`
- `Comprobacion(nombre: str, ok: bool, detalle: str)`
- `juzgar(comprobaciones: list[Comprobacion]) -> Veredicto`
- `Veredicto(ok: bool, motivos: list[str], comprobaciones: list[Comprobacion])`
- `ok` solo si todas pasan. `motivos` lleva el `detalle` de las que fallan, tal
  cual, sin reescribir cifras. Con lista vacía, `ok=False` y un motivo que lo diga.

`verificador/informe.py`
- `markdown(veredicto: Veredicto, titulo: str, url: str = "") -> str`
- Título, una línea por comprobación con ✅ o ❌, los motivos si falla y el enlace.
- Sin tablas markdown y sin encabezados `#` dentro del cuerpo.

## Cómo se usa

```bash
python -m verificador --repo https://github.com/o/r --ref refs/pull/51/head \
    --test "python -m unittest discover -s tests" \
    --presupuesto "cfd_lab/*.py=300"
```

## Reglas del proyecto

- Librería estándar. Ninguna dependencia nueva.
- Los tests son la especificación: no se tocan para que pasen.
- Un PR por módulo, acotado. No se fusiona.
