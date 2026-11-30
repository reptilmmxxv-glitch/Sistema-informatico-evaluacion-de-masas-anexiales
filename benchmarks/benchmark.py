"""Benchmark de tiempos de cálculo y generación de PDF.

Mide por separado las operaciones que realiza la aplicación:

* IOTA Simple Rules.
* Proporción de tejido sólido y modelo ADNEX (con y sin CA-125).
* Generación del informe PDF (con y sin ADNEX).

Uso:
    python benchmarks/benchmark.py
    python benchmarks/benchmark.py --runs 50 --warmup 10
"""

from __future__ import annotations

import argparse
import statistics
import sys
import time
from datetime import date, datetime
from pathlib import Path

# Permite ejecutar el script directamente sin instalar el proyecto.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# Evita caracteres corruptos en consolas Windows con página de códigos antigua.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from utils.adnex_model import (  # noqa: E402
    calculate_adnex,
    calculate_solid_proportion,
)
from utils.case_model import build_case_data  # noqa: E402
from utils.pdf_generator import generate_pdf_report  # noqa: E402
from utils.simple_rules import evaluate_simple_rules  # noqa: E402


def _measure(func, runs: int, warmup: int) -> list[float]:
    """Devuelve los tiempos en milisegundos de ``runs`` ejecuciones."""

    for _ in range(warmup):
        func()

    samples: list[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        func()
        samples.append((time.perf_counter() - start) * 1000.0)
    return samples


def _format_row(name: str, samples: list[float]) -> str:
    return (
        f"{name:<34} "
        f"{statistics.mean(samples):8.3f} ms  "
        f"{statistics.median(samples):8.3f} ms  "
        f"{min(samples):8.3f} ms  "
        f"{max(samples):8.3f} ms"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--runs",
        type=int,
        default=20,
        help="Repeticiones medidas por operación (por defecto: 20).",
    )
    parser.add_argument(
        "--warmup",
        type=int,
        default=3,
        help="Ejecuciones previas no medidas (por defecto: 3).",
    )
    args = parser.parse_args()

    if args.runs < 1 or args.warmup < 0:
        parser.error("--runs debe ser >= 1 y --warmup >= 0.")

    case_data = build_case_data(
        identifier="CASO-2026-001",
        age=52,
        study_date=date(2026, 1, 15),
        side="Izquierdo",
        notes="Masa anexial de 62 mm, componente sólido de 21 mm.",
    )

    simple_rules = evaluate_simple_rules({"B1": True, "B3": True}, {})
    pst = calculate_solid_proportion(21.0, 62.0)
    adnex_with_ca125 = calculate_adnex(
        age=52,
        mdl=62.0,
        pst=pst,
        tcl=0,
        nps=2,
        sha=0,
        asc=0,
        onc=0,
        ca125=35.0,
    )
    adnex_without_ca125 = calculate_adnex(
        age=52,
        mdl=62.0,
        pst=pst,
        tcl=1,
        nps=1,
        sha=1,
        asc=0,
        onc=1,
        ca125=None,
    )
    pdf_with_adnex = generate_pdf_report(
        case_data=case_data,
        simple_rules=simple_rules,
        adnex=adnex_with_ca125,
        adnex_requested=True,
        evaluation_date=datetime(2026, 1, 15, 10, 30),
    )

    scenarios = {
        "IOTA Simple Rules": lambda: evaluate_simple_rules(
            {"B1": True, "B3": True}, {"M2": True}
        ),
        "Proporción tejido sólido": lambda: calculate_solid_proportion(21.0, 62.0),
        "ADNEX con CA-125": lambda: calculate_adnex(
            age=52,
            mdl=62.0,
            pst=pst,
            nps=2,
            ca125=35.0,
        ),
        "ADNEX sin CA-125": lambda: calculate_adnex(
            age=52,
            mdl=62.0,
            pst=pst,
            tcl=1,
            nps=1,
            sha=1,
            onc=1,
            ca125=None,
        ),
        "PDF (solo Simple Rules)": lambda: generate_pdf_report(
            case_data=case_data,
            simple_rules=simple_rules,
            adnex=None,
            adnex_requested=False,
            evaluation_date=datetime(2026, 1, 15, 10, 30),
        ),
        "PDF (Simple Rules + ADNEX)": lambda: generate_pdf_report(
            case_data=case_data,
            simple_rules=simple_rules,
            adnex=adnex_with_ca125,
            adnex_requested=True,
            evaluation_date=datetime(2026, 1, 15, 10, 30),
        ),
    }

    print(
        f"Benchmark SIEMA · {args.runs} ejecuciones por operación "
        f"(warmup: {args.warmup})"
    )
    print(
        f"{'Operación':<34} {'Media':>11}  {'Mediana':>11}  "
        f"{'Mínimo':>11}  {'Máximo':>11}"
    )
    print("-" * 88)
    for name, func in scenarios.items():
        samples = _measure(func, args.runs, args.warmup)
        print(_format_row(name, samples))

    print("-" * 88)
    print(f"Tamaño del PDF con ADNEX: {len(pdf_with_adnex)} bytes.")
    print(
        "Riesgo ADNEX sin CA-125 (referencia): "
        f"{adnex_without_ca125.malignancy_percentage:.1f} %."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
