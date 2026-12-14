"""Pruebas de la interfaz de Streamlit con ``AppTest``.

Comprueban que el selector de proyecciones papilares ofrece las opciones
0, 1, 2, 3 y «4 o más», y que el cálculo ADNEX se ejecuta al elegir la
categoría agrupada.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


class ADNEXInterfaceTests(unittest.TestCase):
    """Interacción con el bloque ADNEX de la aplicación."""

    def test_papillary_projection_options_and_calculation(self) -> None:
        app = AppTest.from_file(str(APP_PATH), default_timeout=60).run()
        self.assertEqual(list(app.exception), [])

        app.checkbox(key="siema_g0_apply_adnex").check().run()
        self.assertEqual(list(app.exception), [])

        nps = app.selectbox(key="siema_g0_nps")
        self.assertEqual(nps.options, ["0", "1", "2", "3", "4 o más"])

        nps.select("4 o más").run()
        self.assertEqual(list(app.exception), [])
        self.assertEqual(app.selectbox(key="siema_g0_nps").value, "4 o más")

        app.button(key="siema_g0_calculate_adnex").click().run()
        self.assertEqual(list(app.exception), [])

        result = app.session_state.adnex_result
        self.assertIsNotNone(result)
        assert result is not None
        self.assertEqual(result.inputs["nps"], 4.0)
        self.assertEqual(result.inputs["nps_entered"], 4.0)

        variables = {
            row["Variable"]: row["Valor"]
            for _, row in app.table[0].value.iterrows()
        }
        self.assertEqual(variables["Proyecciones papilares"], "4 o más")


if __name__ == "__main__":
    unittest.main()
