#!/usr/bin/env python3
"""Check exact reproduction and subgroup/denominator invariants."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def main():
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        subprocess.run([sys.executable, str(ROOT / "scripts/squidwards_locality_analysis.py"),
                        "--out-dir", str(dest)], check=True)
        for target, subdir in (("synthetic.csv", "assets"), ("results.json", "assets"),
                               ("segments.svg", "figures")):
            name = "squidwards-locality-" + target
            assert (dest / name).read_bytes() == (ROOT / subdir / name).read_bytes()
        with (dest / "squidwards-locality-synthetic.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        assert len(rows) == 1_800
        assert set(rows[0]) == {"distance_band", "brewery_visit_frequency", "repeat_visit_intent",
                                "menu_preference", "main_barrier", "event_preference"}
        j = json.loads((dest / "squidwards-locality-results.json").read_text())
        for analysis in (j["primary"], j["sensitivity"]):
            g = analysis["location"]
            assert sum(g[k] for k in ("local", "nonlocal", "unknown")) == g["total"] == len(rows)
            assert g["known_location"] == 1_587 and g["unknown"] == 213
            assert g["local_among_known"]["share"] == g["local"] / g["known_location"]
            assert g["all_rows_local_bounds"] == [g["local"]/len(rows), (g["local"]+g["unknown"])/len(rows)]
            by_segment = analysis["segments"]
            assert sum(s["n"] for s in by_segment) == len(rows)
            assert by_segment[0]["locality"] == "Local" and by_segment[0]["regular"] is True
            assert by_segment[0]["high_repeat_intent"]["share"] == max(
                r["high_repeat_intent"]["share"] for r in by_segment)
            assert sum(r["high_repeat_intent"]["count"] for r in by_segment) == sum(
                r["repeat_visit_intent"] in ("Likely", "Very likely") for r in rows)
            for groups in analysis["preferences"].values():
                for choices in groups.values():
                    assert sum(option["count"] for option in choices) == choices[0]["n"]
                    assert choices[0]["count"] == max(option["count"] for option in choices)
        assert j["primary"]["location"]["local"] == 838
        assert j["primary"]["segments"][0]["high_repeat_intent"]["count"] == 295
        assert j["primary"]["segments"][0]["n"] == 392
        assert j["primary"]["preferences"]["menu_preference"]["Local weekly+"][0]["label"] == (
            "Rotating small-batch beers")
        events = j["primary"]["preferences"]["event_preference"]
        assert events["Local weekly+"][0]["label"] == "Live music"
        for label, expect_count, expect_n in (("Local weekly+", 266, 392),
                                                ("Everyone else", 340, 1408),
                                                ("All responses", 606, 1800)):
            music = next(r for r in events[label] if r["label"] == "Live music")
            assert music["count"] == expect_count and music["n"] == expect_n
        assert j["sensitivity"]["location"]["local"] == 1187
        assert ET.parse(dest / "squidwards-locality-segments.svg").getroot().tag.endswith("}svg")
    print("Boston locality dataset, segment totals, intent, preference rankings, bounds, and SVG checks passed.")


if __name__ == "__main__":
    main()
