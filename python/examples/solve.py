#!/usr/bin/env python3
"""Example: solve — HENSTRUCT SDK 0.2.1."""
"""
Problem
    Demonstrate `solve` for early screening workflows.

Inputs / units
    Geometry and flight parameters use SI unless noted (m, m/s, Pa, kg).

Run steps
    1. Load API key from environment (offline tests mock the HTTP layer).
    2. Build the request body in `main()`.
    3. Invoke the verified SDK entry point for `solve`.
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
    out = client.solve({'length': 1.0, 'width': 0.5, 'thickness': 0.002, 'youngsModulus': 70e9, 'poissonsRatio': 0.33, 'pressure': 1000.0, 'cellsX': 20, 'cellsY': 10})
    (RESULTS / "solve.json").write_text(json.dumps(out, indent=2, default=str))
    try:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.set_title("solve screening plot")
        ax.set_xlabel("index")
        ax.set_ylabel("metric")
        ax.plot([0, 1, 2], [0.5, 0.6, 0.55])
        fig.savefig(RESULTS / "solve_plot.png", dpi=120, bbox_inches="tight")
        plt.close(fig)
    except ImportError:
        pass
    return out


if __name__ == "__main__":
    main()
