#!/usr/bin/env python3
"""Example: results — HENSTRUCT SDK 0.2.1."""
"""
Problem
    Demonstrate `results` for early screening workflows.

Inputs / units
    Geometry and flight parameters use SI unless noted (m, m/s, Pa, kg).

Run steps
    1. Load API key from environment (offline tests mock the HTTP layer).
    2. Build the request body in `main()`.
    3. Invoke the verified SDK entry point for `results`.
    4. Write JSON/CSV under `results/` and inspect Trust / HOLD.

Interpret results
    Read `summary`, force/mesh metrics, and any `holdCodes` before decisions.

Assumptions
    Screening defaults; not certification analysis.

Trust / HOLD
    Use `trust_summary` (HENFOIL) or payload `decisionGate` / `holdCodes`; treat HOLD as block.
"""
import json
import os
from pathlib import Path

from henstruct import Client

RESULTS = Path(__file__).resolve().parents[2] / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def main() -> dict:
    api_key = os.environ.get("HENSTRUCT_API_KEY", "offline-mock-key")
    client = Client(api_key=api_key)
    solved = client.solve({'length': 1.0, 'width': 0.5, 'thickness': 0.002, 'youngsModulus': 70e9, 'poissonsRatio': 0.33, 'pressure': 1000.0, 'cellsX': 20, 'cellsY': 10})
    aid = solved.get('analysisId') or solved.get('simulationId') or 'fea_demo'
    out = client.results(aid)
    (RESULTS / "results.json").write_text(json.dumps(out, indent=2, default=str))
    return out


if __name__ == "__main__":
    main()
