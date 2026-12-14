"""Pruebas de la zona horaria de Santiago de Chile.

Las fechas y horas de evaluación deben mostrarse en la hora local de
Santiago de Chile, con independencia de la zona horaria del servidor.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from utils.time_utils import SANTIAGO_TZ, TIMEZONE_NAME, localize, now_santiago


class SantiagoTimezoneTests(unittest.TestCase):
    def test_timezone_is_santiago_de_chile(self) -> None:
        self.assertEqual(TIMEZONE_NAME, "America/Santiago")
        self.assertEqual(str(SANTIAGO_TZ), TIMEZONE_NAME)

    def test_now_santiago_is_aware_and_uses_chilean_offset(self) -> None:
        current = now_santiago()

        self.assertIsNotNone(current.tzinfo)
        self.assertEqual(current.tzinfo, SANTIAGO_TZ)
        self.assertIn(int(current.utcoffset().total_seconds()), (-3 * 3600, -4 * 3600))

    def test_naive_datetime_is_interpreted_as_santiago(self) -> None:
        localized = localize(datetime(2026, 1, 15, 10, 30))

        self.assertEqual(localized.hour, 10)
        self.assertEqual(localized.minute, 30)
        self.assertEqual(localized.tzinfo, SANTIAGO_TZ)

    def test_utc_datetime_is_converted_to_santiago(self) -> None:
        localized = localize(datetime(2026, 1, 15, 13, 30, tzinfo=timezone.utc))

        self.assertEqual((localized.hour, localized.minute), (10, 30))
        self.assertEqual(localized.tzinfo, SANTIAGO_TZ)

    def test_localize_without_value_returns_santiago_now(self) -> None:
        localized = localize()

        self.assertEqual(localized.tzinfo, SANTIAGO_TZ)


if __name__ == "__main__":
    unittest.main()
