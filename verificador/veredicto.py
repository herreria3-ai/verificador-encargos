"""Juntar comprobaciones en un veredicto que no adorne malas noticias."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Comprobacion:
    nombre: str
    ok: bool
    detalle: str = ""


@dataclass
class Veredicto:
    ok: bool
    motivos: list[str] = field(default_factory=list)
    comprobaciones: list[Comprobacion] = field(default_factory=list)


def juzgar(comprobaciones: list[Comprobacion]) -> Veredicto:
    """Veredicto a partir de las comprobaciones.

    Contrato (tests/test_veredicto.py):
      - ok solo si todas pasan.
      - `motivos` lleva el detalle de las que fallan, literalmente.
      - Sin comprobaciones: ok=False y un motivo explicando que no se comprobo nada.
    """
    raise NotImplementedError("por implementar")
