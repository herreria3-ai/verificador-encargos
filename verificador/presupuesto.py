"""Medir el tamano real de los ficheros que cuentan (los de produccion)."""
from __future__ import annotations

from pathlib import Path


def medir(ficheros: list[Path], maximo: int) -> dict:
    """Cuenta lineas utiles por fichero y compara con `maximo`.

    Contrato (tests/test_presupuesto.py):
      - Cuenta lineas no vacias que no empiecen por '#'.
      - Devuelve {"total", "por_fichero", "exceso", "faltan", "ok"}.
      - `por_fichero` usa el nombre del fichero como clave.
      - Un fichero inexistente va a `faltan` y deja ok=False.
      - `maximo` se aplica a cada fichero, no al total.
    """
    raise NotImplementedError("por implementar")
