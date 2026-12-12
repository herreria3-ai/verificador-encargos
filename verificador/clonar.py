"""Clonar el head de un PR en un directorio limpio, sin tocar el original."""
from __future__ import annotations

from pathlib import Path


class ErrorClonado(RuntimeError):
    """El clonado fallo. Lleva el stderr de git en el mensaje."""


def clonar(origen: str, ref: str, destino: Path) -> Path:
    """Trae `ref` de `origen` a `destino` y devuelve `destino`.

    Contrato (tests/test_clonar.py):
      - git init + remote add origin + fetch --depth 1 origin <ref> + checkout FETCH_HEAD.
      - Sirve cualquier origen que git entienda, incluido file:///... .
      - Si ya existe `destino` con contenido, se usa tal cual (idempotente).
      - Cualquier fallo de git: lanza ErrorClonado con el stderr dentro.
    """
    raise NotImplementedError("por implementar")
