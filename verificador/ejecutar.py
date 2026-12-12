"""Ejecutar un comando y devolver su resultado sin dramatizar los fallos."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Resultado:
    rc: int
    salida: str
    segundos: float


def ejecutar(orden: list[str], cwd: Path, timeout: float = 600) -> Resultado:
    """Ejecuta `orden` en `cwd` y devuelve Resultado.

    Contrato (lo fijan los tests de tests/test_ejecutar.py):
      - rc 0 si el comando termina bien; rc real si termina mal. Nunca lanza por rc.
      - `salida` mezcla stdout y stderr, decodificando con errors="replace".
      - `segundos` es tiempo de pared, mayor o igual que 0.
      - Si se agota `timeout`: rc=124 y el proceso se mata.
      - Si la orden no existe: rc=127, sin excepción.
    """
    raise NotImplementedError("por implementar")
