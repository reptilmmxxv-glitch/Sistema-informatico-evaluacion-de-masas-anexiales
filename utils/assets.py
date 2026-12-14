"""Recursos gráficos de referencia de las IOTA Simple Rules.

Cada criterio (B1-B5 y M1-M5) dispone de un panel de ecografía de ejemplo que
se muestra junto al interruptor correspondiente en el Paso 1 de la interfaz.

Los archivos se guardan en ``assets/iota_simple_rules/`` dentro del proyecto.
Si el directorio no está disponible (por ejemplo, en una instalación sin los
recursos), la interfaz simplemente omite la imagen.

Las imágenes se incrustan en la interfaz como data URI (base64) para que se
muestren también en Streamlit Community Cloud, donde el gestor de archivos
multimedia de Streamlit puede fallar al servir archivos locales.
"""

from __future__ import annotations

import base64
from functools import lru_cache
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
IMAGE_DIR = ASSETS_DIR / "iota_simple_rules"

IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png")
IMAGE_MIME_TYPES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
}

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


@lru_cache(maxsize=None)
def feature_image_data_uri(code: str) -> str | None:
    """Devuelve la imagen de referencia codificada como data URI base64.

    La imagen se incrusta directamente en el HTML de la interfaz para evitar
    el gestor de archivos multimedia de Streamlit, que en Streamlit Community
    Cloud puede devolver imágenes rotas al servir archivos locales.

    Args:
        code: Código del criterio (por ejemplo, ``"B3"`` o ``"M2"``).

    Returns:
        Una cadena ``data:image/...;base64,...`` lista para usar en una
        etiqueta ``<img>``, o ``None`` si el recurso no está disponible.
    """

    path = feature_image_path(code)
    if path is None:
        return None

    mime_type = IMAGE_MIME_TYPES.get(path.suffix.lower(), "application/octet-stream")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


__all__ = [
    "ASSETS_DIR",
    "FEATURE_IMAGE_CODES",
    "IMAGE_DIR",
    "feature_image_data_uri",
    "feature_image_path",
]
