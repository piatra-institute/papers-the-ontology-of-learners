"""Recompute every exact check, linear program, exhaustive enumeration, and figure from scratch.

Usage (from simulation/): uv run python run_all.py
"""
from __future__ import annotations

import json
import logging
import platform
import time
from pathlib import Path

import matplotlib
import numpy as np
import scipy

import boundaries
import collective_repair
import figures
import finite_donor
import predictability

HERE = Path(__file__).resolve().parent


def main() -> None:
    logging.getLogger("fontTools").setLevel(logging.ERROR)
    t0 = time.time()
    results: dict = {}

    results["boundaries"] = boundaries.study()
    print(f"boundaries: done at {time.time() - t0:.2f} s", flush=True)

    results["finite_donor"] = finite_donor.study()
    print(f"finite_donor: done at {time.time() - t0:.2f} s", flush=True)

    results["predictability"] = predictability.study()
    print(f"predictability: done at {time.time() - t0:.2f} s", flush=True)

    results["collective_repair"] = collective_repair.study()
    print(f"collective_repair: done at {time.time() - t0:.2f} s", flush=True)

    results["figures"] = figures.draw_all(
        HERE.parent / "paper" / "figures",
        results["boundaries"],
        results["finite_donor"],
        results["predictability"],
        results["collective_repair"],
    )
    results["environment"] = {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "matplotlib": matplotlib.__version__,
    }

    out = HERE / "output" / "results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=1) + "\n")
    print(f"wrote {out.name} after {time.time() - t0:.2f} s")


if __name__ == "__main__":
    main()
