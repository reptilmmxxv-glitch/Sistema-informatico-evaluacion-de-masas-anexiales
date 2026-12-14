"""Fecha y hora en la zona horaria de Santiago de Chile.

Streamlit Community Cloud ejecuta las aplicaciones en Estados Unidos, por lo
que ``datetime.now()`` devuelve la hora UTC. Las fechas de evaluación y el
nombre del informe deben expresarse en la hora local de Santiago de Chile.

La zona horaria se obtiene del paquete ``tzdata`` (incluido en
``requirements.txt``), que garantiza las reglas de horario de verano de Chile
tanto en Windows como en Linux.
"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

TIMEZONE_NAME = "America/Santiago"
TIMEZONE_LABEL = "hora de Santiago de Chile"


def _load_timezone() -> ZoneInfo:
    try:
        return ZoneInfo(TIMEZONE_NAME)
    except ZoneInfoNotFoundError as exc:  # pragma: no cover - entorno roto
        raise RuntimeError(
            "No se pudo cargar la zona horaria 'America/Santiago'. "
            "Instale el paquete 'tzdata' (incluido en requirements.txt)."
        ) from exc


SANTIAGO_TZ = _load_timezone()


def now_santiago() -> datetime:
    """Devuelve la fecha y hora actuales en Santiago de Chile."""

    return datetime.now(SANTIAGO_TZ)


def localize(value: datetime | None = None) -> datetime:
    """Expresa una fecha y hora en la zona horaria de Santiago de Chile.

    Los valores sin zona horaria se interpretan como hora local de Santiago;
    los valores con zona horaria se convierten a la hora de Santiago.

    Args:
        value: Fecha y hora a convertir. Si se omite, se usa el instante actual.

    Returns:
        ``datetime`` con zona horaria ``America/Santiago``.
    """

    if value is None:
        return now_santiago()
    if value.tzinfo is None:
        return value.replace(tzinfo=SANTIAGO_TZ)
    return value.astimezone(SANTIAGO_TZ)


__all__ = [
    "SANTIAGO_TZ",
    "TIMEZONE_LABEL",
    "TIMEZONE_NAME",
    "localize",
    "now_santiago",
]
