"""Recursos gráficos de referencia de las IOTA Simple Rules.

Cada criterio (B1-B5 y M1-M5) dispone de un panel de ecografía de ejemplo que
se muestra junto al interruptor correspondiente en el Paso 1 de la interfaz.

Los archivos se guardan en ``assets/iota_simple_rules/`` dentro del proyecto.
Si el directorio no está disponible (por ejemplo, en una instalación sin los
recursos), la interfaz simplemente omite la imagen.
"""

from __future__ import annotations

from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
IMAGE_DIR = ASSETS_DIR / "iota_simple_rules"

IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png")

#: Criterios que disponen de imagen de referencia.
FEATURE_IMAGE_CODES: tuple[str, ...] = (
    "B1",
    "B2",
    "B3",
    "B4",
    "B5",
    "M1",
    "M2",
    "M3",
    "M4",
    "M5",
)


def feature_image_path(code: str) -> Path | None:
    """Devuelve la ruta de la imagen de referencia de un criterio.

    Args:
        code: Código del criterio (por ejemplo, ``"B3"`` o ``"M2"``).

    Returns:
        La ruta del archivo si existe, o ``None`` si el recurso no está
        disponible.
    """

    if code not in FEATURE_IMAGE_CODES:
        return None

    for suffix in IMAGE_SUFFIXES:
        candidate = IMAGE_DIR / f"{code}{suffix}"
        if candidate.is_file():
            return candidate

    return None


__all__ = [
    "ASSETS_DIR",
    "FEATURE_IMAGE_CODES",
    "IMAGE_DIR",
    "feature_image_path",
]
