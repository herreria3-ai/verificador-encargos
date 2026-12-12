"""Convertir un veredicto en texto que se pueda leer en el movil."""
from __future__ import annotations

from .veredicto import Veredicto


def markdown(veredicto: Veredicto, titulo: str, url: str = "") -> str:
    """Informe en markdown, corto y sin tablas.

    Contrato (tests/test_informe.py):
      - Primera linea: el titulo.
      - Una linea por comprobacion: "OK" o "FALLO", su nombre y su detalle.
      - Si falla, seccion de motivos.
      - Al final, el enlace si se pasa.
      - Ni tablas markdown ni encabezados con '#'.
    """
    raise NotImplementedError("por implementar")
