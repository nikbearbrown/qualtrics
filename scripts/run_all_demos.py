#!/usr/bin/env python3
"""Build all six fictional teaching analyses on this machine; no external services."""
import argparse
from pathlib import Path
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    root = parser.parse_args().out_dir.resolve()
    if root.exists() and (not root.is_dir() or any(root.iterdir())):
        parser.error("choose a fresh, empty output directory")
    try:
        import numpy, scipy, matplotlib
    except ImportError:
        parser.error("install optional demo dependencies: python -m pip install -r requirements-factor-analysis.txt")
    here = Path(__file__).resolve().parent
    root.mkdir(parents=True, exist_ok=True)
    modules = {
        "descriptive": "run_brewery_example.py",
        "factor-analysis": "squidwards_factor_analysis.py",
        "comments": "aggregate_comment_themes.py",
        "conditional-interest": "squidwards_conditional_analysis.py",
        "boston-locality": "squidwards_locality_analysis.py",
        "live-music-pilot": "squidwards_music_pilot.py",
    }
    for name, script in modules.items():
        print(f"Running {name}", flush=True)
        subprocess.run([sys.executable, str(here / script), "--out-dir", str(root / name)], check=True)
    print(f"All fictional examples: {root}")

if __name__ == "__main__":
    main()
