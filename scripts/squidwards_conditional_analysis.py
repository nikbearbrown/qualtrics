#!/usr/bin/env python3
"""Reproduce a synthetic Squidward's Brewery conditional-analysis lesson."""
from __future__ import annotations

import argparse
import csv
import json
from math import sqrt
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

SEED = 774212
N_RESPONSES = 4800
AGE = ("21–29", "30–44", "45–64", "65+")
VISITS = ("Less than monthly", "Monthly", "Weekly or more")
INTEREST = ("Not at all interested", "Slightly interested", "Moderately interested",
            "Very interested", "Extremely interested")
AGE_PROBABILITIES = (0.24, 0.29, 0.29, 0.18)
VISIT_GIVEN_AGE = ((0.12, 0.25, 0.63), (0.25, 0.43, 0.32),
                   (0.42, 0.40, 0.18), (0.65, 0.25, 0.10))
AGE_SHIFT = (-0.25, -0.12, 0.07, 0.21)
VISIT_SHIFT = (-0.90, 0.0, 1.15)
THRESHOLDS = (-1.15, -0.35, 0.35, 1.10)
BOOTSTRAPS = 4000
Z_95 = 1.959963984540054


def simulate(n: int = N_RESPONSES, seed: int = SEED) -> np.ndarray:
    """Return age code (zero-based), visit code (zero-based), interest (1–5)."""
    rng = np.random.default_rng(seed)
    age = rng.choice(len(AGE), size=n, p=AGE_PROBABILITIES)
    visit = np.empty(n, dtype=int)
    for i, weights in enumerate(VISIT_GIVEN_AGE):
        mask = age == i
        visit[mask] = rng.choice(len(VISITS), size=int(mask.sum()), p=weights)
    latent = np.array(AGE_SHIFT)[age] + np.array(VISIT_SHIFT)[visit] + rng.logistic(size=n)
    interest = np.searchsorted(THRESHOLDS, latent, side="right") + 1
    return np.column_stack((age, visit, interest))


def wilson(k: int, n: int) -> list[float]:
    """Wilson score interval for an observed binomial proportion."""
    p = k / n
    den = 1 + Z_95**2 / n
    center = (p + Z_95**2 / (2 * n)) / den
    half = Z_95 / den * sqrt(p * (1 - p) / n + Z_95**2 / (4 * n**2))
    return [max(0.0, center - half), min(1.0, center + half)]


def summarize(rows: np.ndarray) -> dict:
    rows = np.asarray(rows)
    if rows.ndim != 2 or rows.shape[1] != 3 or not len(rows):
        raise ValueError("Expected a nonempty matrix with age, visits and interest fields.")
    if not (np.isin(rows[:, 0], range(len(AGE))).all()
            and np.isin(rows[:, 1], range(len(VISITS))).all()
            and np.isin(rows[:, 2], range(1, 6)).all()):
        raise ValueError("Unexpected age, visit or interest category.")
    age, visit, interest = rows.T
    extreme = interest == 5
    n_cells = np.zeros((len(AGE), len(VISITS)), dtype=int)
    k_cells = np.zeros_like(n_cells)
    np.add.at(n_cells, (age, visit), 1)
    np.add.at(k_cells, (age, visit), extreme.astype(int))
    if np.any(n_cells < 30):
        raise ValueError("At least one age×visit cell has fewer than 30 observations; "
                         "do not standardize without reviewing sparse cells or changing the target.")
    weights = n_cells.sum(axis=0) / len(rows)
    p_cells = k_cells / n_cells
    # Nonparametric bootstrap within each age×visit cell. For a binary outcome,
    # drawing the success count from Binomial(n, observed proportion) is exactly
    # equivalent to resampling n outcomes with replacement from that cell.
    rng = np.random.default_rng(SEED + 1)
    boot_cells = rng.binomial(n_cells, p_cells, size=(BOOTSTRAPS, *n_cells.shape)) / n_cells
    boot_adjusted = boot_cells @ weights
    result = {
        "data": "fully synthetic; no public survey submissions",
        "n": len(rows),
        "extremely_interested_code": 5,
        "overall_counts_by_interest": {label: int((interest == i).sum())
                                       for i, label in enumerate(INTEREST, start=1)},
        "target_visit_mix": dict(zip(VISITS, map(float, weights))),
        "visit_frequency": [],
        "age_groups": [],
        "age_visit_cells": [],
    }
    for j, band in enumerate(VISITS):
        n, k = int(n_cells[:, j].sum()), int(k_cells[:, j].sum())
        result["visit_frequency"].append(
            {"frequency": band, "n": n, "n_extremely": k,
             "observed": k / n, "observed_wilson_95": wilson(k, n)})
    for i, band in enumerate(AGE):
        n, k = int(n_cells[i].sum()), int(k_cells[i].sum())
        result["age_groups"].append(
            {"age_band": band, "n": n, "n_extremely": k,
             "observed": k / n, "observed_wilson_95": wilson(k, n),
             "adjusted": float(p_cells[i] @ weights),
             "adjusted_bootstrap_95": np.quantile(boot_adjusted[:, i], [0.025, 0.975]).tolist()})
        for j, freq in enumerate(VISITS):
            n_cell, k_cell = int(n_cells[i, j]), int(k_cells[i, j])
            result["age_visit_cells"].append(
                {"age_band": band, "frequency": freq, "n": n_cell, "n_extremely": k_cell,
                 "observed": k_cell / n_cell, "observed_wilson_95": wilson(k_cell, n_cell)})
    return result


def figure(results: dict, path: Path) -> None:
    """Forest-style chart: point estimates and 95% intervals on the same scale."""
    mpl.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "squidwards-conditional",
                         "font.family": "DejaVu Sans", "axes.titlecolor": "#132b34",
                         "axes.labelcolor": "#132b34", "xtick.color": "#132b34",
                         "ytick.color": "#132b34"})
    fig, ax = plt.subplots(figsize=(10, 5.5))
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    fig.subplots_adjust(top=0.75, bottom=0.24, left=0.15, right=0.94)

    fig.text(0.07, 0.91, "Who is extremely interested in an AI assistant?",
             fontsize=19, fontweight="bold", color="#132b34")
    fig.text(0.07, 0.84, "Synthetic responses  •  The age pattern changes when visit frequency is held comparable.",
             fontsize=10.5, color="#32525b")
    for key, interval, label, color, marker, offset in (
        ("observed", "observed_wilson_95", "Observed", "#035b76", "o", 0.135),
        ("adjusted", "adjusted_bootstrap_95", "Adjusted to a shared visit mix", "#9d3d06", "D", -0.135),
    ):
        for j, row in enumerate(results["age_groups"]):
            p, (lo, hi) = row[key] * 100, [x * 100 for x in row[interval]]
            if not lo <= p <= hi:
                raise ValueError("Plot expects interval to contain estimate.")
            ax.errorbar(p, len(AGE)-1-j+offset, xerr=[[p-lo], [hi-p]], color=color, fmt=marker,
                        capsize=3, markersize=7, linewidth=1.8, label=label if j == 0 else None)
            ax.text(hi + 1.25, len(AGE)-1-j+offset, f"{p:.1f}%", color=color,
                    va="center", fontsize=9.5, fontweight="bold")
    hi = max(max(r["observed_wilson_95"] + r["adjusted_bootstrap_95"])
             for r in results["age_groups"]) * 100
    xmax = max(50, 10 * np.ceil((hi + 7) / 10))
    ax.set_xlim(0, xmax)
    ax.set_xticks(np.arange(0, xmax+1, 10), [f"{v:.0f}%" for v in np.arange(0, xmax+1, 10)])
    ax.set_ylim(-0.5, len(AGE)-0.5)
    ax.set_yticks(list(range(len(AGE)-1, -1, -1)), AGE)
    ax.set_xlabel("Share choosing “Extremely interested”", labelpad=10)
    ax.tick_params(axis="both", length=0)
    ax.grid(axis="x", color="#d4dee1", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower left", bbox_to_anchor=(0.064, 0.075),
               frameon=False, ncol=2, fontsize=10, handletextpad=0.8)
    fig.text(0.07, 0.035, f"n = {results['n']:,} simulated adults   •   Whiskers show 95% intervals   •   Association, not causation",
             fontsize=9, color="#32525b")
    fig.savefig(path, format="svg", metadata={
        "Date": None, "Title": "Observed and visit-frequency-adjusted extreme AI interest by age",
        "Description": "Percent choosing Extremely interested by age in synthetic data. Observed decreases with age; "
                       "adjusted estimates use the same visit mix. The Markdown companion provides exact values."
    })
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("build/squidwards-conditional-analysis"))
    args = parser.parse_args()
    directory = args.out_dir
    directory.mkdir(parents=True, exist_ok=True)
    rows = simulate()
    with (directory / "squidwards-conditional-synthetic.csv").open(
            "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["age_band", "visit_frequency", "ai_interest"])
        writer.writerows((AGE[a], VISITS[v], i) for a, v, i in rows)
    result = summarize(rows)
    with (directory / "squidwards-conditional-results.json").open("w", encoding="utf-8") as f:
        f.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    figure(result, directory / "squidwards-conditional-interest.svg")
    print(f"Wrote the {len(rows):,}-row synthetic dataset, summary and chart to {directory}")


if __name__ == "__main__":
    main()
