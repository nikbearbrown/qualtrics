#!/usr/bin/env python3
"""Reproduce the published synthetic conditional-analysis artifacts."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import squidwards_conditional_analysis as lesson


def main():
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        env = {**os.environ, "MPLBACKEND": "Agg", "MPLCONFIGDIR": str(directory / ".mpl-cache"),
               "XDG_CACHE_HOME": str(directory / ".cache")}
        subprocess.run([sys.executable, str(ROOT / "scripts/squidwards_conditional_analysis.py"),
                        "--out-dir", str(directory)], check=True, env=env)

        csv_name = "squidwards-conditional-synthetic.csv"
        rows = list(csv.DictReader((directory / csv_name).open(encoding="utf-8")))
        assert len(rows) == lesson.N_RESPONSES == 4_800
        assert {r["ai_interest"] for r in rows} == {"1", "2", "3", "4", "5"}
        assert (directory / csv_name).read_bytes() == (ROOT / "assets" / csv_name).read_bytes()
        result_name = "squidwards-conditional-results.json"
        j = json.loads((directory / result_name).read_text())
        assert j == json.loads((ROOT / "assets" / result_name).read_text())
        assert j["overall_counts_by_interest"]["Extremely interested"] == 1346
        assert sum(r["n"] for r in j["age_visit_cells"]) == len(rows)
        assert sum(r["n_extremely"] for r in j["age_groups"]) == 1346
        assert min(r["n"] for r in j["age_visit_cells"]) == 77
        young, *middle, old = j["age_groups"]
        assert young["observed"] > old["observed"]
        assert young["adjusted"] < old["adjusted"]
        for r in j["age_groups"]:
            weighted = sum(cell["observed"] * j["target_visit_mix"][cell["frequency"]]
                           for cell in j["age_visit_cells"] if cell["age_band"] == r["age_band"])
            assert np.isclose(r["adjusted"], weighted)
            for k, bounds in (("observed", "observed_wilson_95"), ("adjusted", "adjusted_bootstrap_95")):
                lo, hi = r[bounds]
                assert 0 <= lo <= r[k] <= hi <= 1
        svg = directory / "squidwards-conditional-interest.svg"
        assert ET.parse(svg).getroot().tag.endswith("}svg")
        assert "Adjusted to a shared visit mix" in svg.read_text()

    bad = lesson.simulate()[:20]
    try:
        lesson.summarize(bad)
    except ValueError as error:
        assert "fewer than 30" in str(error)
    else:
        raise AssertionError("Sparse cells should be detected, not extrapolated")
    print("Conditional-analysis CSV, totals, reversal, standardization, intervals, SVG, and sparse-cell check passed.")


if __name__ == "__main__":
    main()
