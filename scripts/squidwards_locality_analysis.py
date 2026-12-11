#!/usr/bin/env python3
"""Generate and analyze a fictional Boston brewery locality lesson (standard library only)."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from html import escape
import json
from math import sqrt
from pathlib import Path
import random

SEED, N = 60257, 1800
BANDS = ("Up to 10 minutes", "Over 10 to 15 minutes", "Over 15 to 30 minutes", "Over 30 minutes", "Unknown")
FREQUENCY = ("Weekly or more", "Monthly", "Less than monthly")
REPEAT = ("Very unlikely", "Unlikely", "Neither likely nor unlikely", "Likely", "Very likely")
MENU = ("Classic beers", "Rotating small-batch beers", "Nonalcoholic drinks", "Snacks and food")
BARRIERS = ("Travel time", "Prices", "Opening hours", "Noise or crowds", "No main barrier")
EVENTS = ("Live music", "Tastings or release nights", "Trivia", "None")
FIELDS = ("travel_time_band", "brewery_visit_frequency", "repeat_visit_intent",
          "menu_preference", "main_barrier", "event_preference")

BAND_QUOTAS = (900, 540, 225, 90, 45)
FREQUENCY_WEIGHTS = ((0.52, 0.29, 0.19), (0.43, 0.35, 0.22),
                     (0.29, 0.42, 0.29), (0.19, 0.31, 0.50))
HIGH_REPEAT = ((0.80, 0.65, 0.53), (0.74, 0.61, 0.47),
               (0.61, 0.50, 0.41), (0.49, 0.40, 0.32))
MENU_WEIGHTS = ((0.18, 0.40, 0.19, 0.23), (0.24, 0.21, 0.16, 0.39))
BARRIER_WEIGHTS = ((0.12, 0.34, 0.21, 0.15, 0.18), (0.53, 0.15, 0.13, 0.09, 0.10))
EVENT_LOCAL_WEEKLY = (0.68, 0.13, 0.11, 0.08)
EVENT_WEIGHTS = ((0.19, 0.38, 0.25, 0.18), (0.24, 0.22, 0.18, 0.36))
Z = 1.959963984540054


def simulate(n: int = N, seed: int = SEED) -> list[dict]:
    """Store only a fictional travel-time band, never coordinates, addresses or IPs."""
    rng = random.Random(seed)
    rows = []
    # Hold the teaching sample at exactly 80% within 15 minutes at N=1,800.
    counts = [round(n * sum(BAND_QUOTAS[:i+1]) / N) - round(n * sum(BAND_QUOTAS[:i]) / N)
              for i in range(len(BAND_QUOTAS))]
    bands = [i for i, count in enumerate(counts) for _ in range(count)]
    rng.shuffle(bands)
    for observed in bands:
        reported = BANDS[observed]
        b = observed if observed < 4 else rng.randrange(4)
        f = rng.choices(range(3), FREQUENCY_WEIGHTS[b])[0]
        # High intent is defined as Likely or Very likely; additional draws preserve all scale levels.
        high = rng.random() < HIGH_REPEAT[b][f]
        response = rng.choices(REPEAT[3:], (0.55, 0.45))[0] if high else rng.choices(
            REPEAT[:3], (0.21, 0.34, 0.45))[0]
        group = int(b >= 2)
        rows.append(dict(zip(FIELDS, (
            reported, FREQUENCY[f], response, rng.choices(MENU, MENU_WEIGHTS[group])[0],
            rng.choices(BARRIERS, BARRIER_WEIGHTS[group])[0],
            rng.choices(EVENTS, EVENT_LOCAL_WEEKLY if not group and f == 0
                        else EVENT_WEIGHTS[group])[0],
        ))))
    return rows


def ratio(k: int, n: int) -> dict:
    if not n:
        return {"n": 0, "count": k, "share": None, "wilson_95": None}
    p = k / n
    den = 1 + Z**2 / n
    center = (p + Z**2 / (2 * n)) / den
    half = Z / den * sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
    return {"n": n, "count": k, "share": p,
            "wilson_95": [0.0 if not k else center - half, 1.0 if k == n else center + half]}


def local_label(band: str, threshold: int) -> str:
    if band == "Unknown":
        return "Unknown"
    return "Local" if BANDS.index(band) < {10: 1, 15: 2}[threshold] else "Nonlocal"


def summarize(rows: list[dict], threshold: int) -> dict:
    valid = (BANDS, FREQUENCY, REPEAT, MENU, BARRIERS, EVENTS)
    if not rows or threshold not in (10, 15):
        raise ValueError("Expected nonempty rows and a locality threshold of 10 or 15 minutes.")
    if any(row.get(k) not in allowed for row in rows for k, allowed in zip(FIELDS, valid)):
        raise ValueError("Data contain an unrecognized synthetic response value.")
    groups = {g: [r for r in rows if local_label(r["travel_time_band"], threshold) == g]
              for g in ("Local", "Nonlocal", "Unknown")}
    n, local, nonlocal_, unknown = len(rows), *(len(g) for g in groups.values())
    geography = {
        "total": n, "local": local, "nonlocal": nonlocal_, "unknown": unknown,
        "known_location": local + nonlocal_,
        "local_among_known": ratio(local, local + nonlocal_),
        "observed_local_among_all": ratio(local, n),
        "all_rows_local_bounds": [local / n, (local + unknown) / n],
        "travel_time_bands": dict((b, sum(r["travel_time_band"] == b for r in rows)) for b in BANDS),
    }
    segments = []
    for name, group in groups.items():
        for regular in (True, False):
            subset = [row for row in group if (row["brewery_visit_frequency"] == FREQUENCY[0]) == regular]
            item = {"locality": name, "regular": regular, "n": len(subset),
                    "share_of_all": len(subset) / n,
                    "share_within_locality": len(subset) / len(group) if group else None}
            high = sum(row["repeat_visit_intent"] in REPEAT[3:] for row in subset)
            item["high_repeat_intent"] = ratio(high, len(subset))
            segments.append(item)
    preferences = {}
    local_weekly = [r for r in groups["Local"] if r["brewery_visit_frequency"] == FREQUENCY[0]]
    local_less_often = [r for r in groups["Local"] if r["brewery_visit_frequency"] != FREQUENCY[0]]
    preference_groups = {**groups, "Local weekly+": local_weekly, "Local less often": local_less_often,
                         "Everyone else": local_less_often + groups["Nonlocal"] + groups["Unknown"],
                         "All responses": rows}
    for field, options in zip(FIELDS[3:], valid[3:]):
        preferences[field] = {}
        for name, group in preference_groups.items():
            counts = Counter(row[field] for row in group)
            preferences[field][name] = [
                {"label": label, **ratio(counts[label], len(group))}
                for label in sorted(options, key=lambda option: -counts[option])]
    return {"threshold_minutes": threshold, "location": geography, "segments": segments,
            "preferences": preferences}


def svg_chart(a: dict) -> str:
    """Two-panel static chart with a text equivalent in the lesson."""
    g, segments = a["location"], a["segments"]
    h = [s["high_repeat_intent"] for s in segments]
    background, ink, muted, line = "#ffffff", "#132b34", "#32525b", "#c7d5da"
    blue, rust, grey = "#006076", "#913c12", "#5f7076"
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 778" role="img" aria-labelledby="title desc">',
        '<title id="title">Boston brewery: locality, repeat-visit intent, and live-music preference</title>',
        '<desc id="desc">Synthetic data only. The top panel distinguishes confirmed local, '
        'nonlocal, and unknown. The middle panel shows intention with 95% Wilson intervals. '
        'The bottom panel compares live-music preferences for local weekly visitors against everyone else. '
        'The Markdown companion supplies exact rates and counts.</desc>',
        f'<rect width="910" height="778" fill="{background}"/>',
        f'<g font-family="DejaVu Sans, Arial, sans-serif" fill="{ink}">',
    ]

    def txt(x, y, value, size=14, color=ink, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" '
                   f'font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>')

    def ln(x1, y1, x2, y2, color, width=1):
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')

    txt(45, 55, "Who is close enough to come back?", 32, bold=True)
    txt(45, 85, "Huntington Avenue next to Northeastern · synthetic responses", 15, muted)
    txt(45, 128, f"Travel-time coverage ({g['total']:,} simulated responses)", 19, bold=True)

    x = 45
    for key, color in (("local", blue), ("nonlocal", rust), ("unknown", grey)):
        width = 820 * g[key] / g["total"]
        out.append(f'<rect x="{x:.3f}" y="148" width="{width:.3f}" height="40" fill="{color}"/>')
        txt(f"{x + width/2:.2f}", 173, f"{key.capitalize()} {g[key]/g['total']:.1%}",
            10 if key == "unknown" else 13, "#ffffff", True, "middle")
        x += width
    txt(45, 213, f"Among those who reported a travel time, {g['local_among_known']['share']:.1%} reported a typical trip of up to 15 minutes.", 13, muted)
    txt(45, 235, f"Across all responses the local share is bounded by {g['all_rows_local_bounds'][0]:.1%} to {g['all_rows_local_bounds'][1]:.1%}, depending on unknowns.", 13, muted)
    ln(45, 260, 865, 260, line)

    txt(45, 295, "High intent to return, by travel time and visit frequency", 19, bold=True)
    txt(45, 319, "High intent = likely or very likely; regular = visits breweries weekly or more.", 13, muted)
    start, end = 323, 789
    for p in (0, 0.25, 0.50, 0.75, 1.0):
        x = start + (end - start) * p
        ln(x, 347, x, 535, line)
        txt(x, 554, f"{p:.0%}", 12, muted, anchor="middle")
    for i, (s, r) in enumerate(zip(segments, h)):
        y = 367 + 30*i
        regular = s["regular"]
        group = s["locality"]
        color = {"Local": blue, "Nonlocal": rust, "Unknown": grey}[group]
        name = group + (" · weekly+" if regular else " · less often")
        txt(45, y+4, name, 14, color, True)
        txt(290, y+4, f"n={s['n']}", 13, muted, anchor="end")
        if r["share"] is None:
            continue
        lo, hi = [start + (end-start)*p for p in r["wilson_95"]]
        mid = start + (end-start)*r["share"]
        ln(lo, y, hi, y, color, 2.2)
        ln(lo, y-4, lo, y+4, color, 2)
        ln(hi, y-4, hi, y+4, color, 2)
        if regular:
            out.append(f'<circle cx="{mid:.2f}" cy="{y}" r="5" fill="{color}"/>')
        else:
            out.append(f'<rect x="{mid-4:.2f}" y="{y-4}" width="8" height="8" fill="#fff" stroke="{color}" stroke-width="2"/>')
        txt(858, y+4, f"{r['share']:.1%}", 14, color, True, "end")
    txt(45, 581, "Whiskers: 95% Wilson intervals. Reported intent is not observed behavior.", 12, muted)
    ln(45, 605, 865, 605, line)
    txt(45, 642, "Live music is a much bigger draw for local regulars", 19, bold=True)
    txt(45, 666, "Share naming live music their top event choice", 13, muted)
    for j, (key, color) in enumerate((("Local weekly+", blue), ("Everyone else", grey))):
        choice = next(p for p in a["preferences"]["event_preference"][key]
                      if p["label"] == "Live music")
        y = 694+j*37
        txt(45, y+12, key, 14, color, True)
        txt(290, y+12, f'{choice["count"]}/{choice["n"]:,}', 13, muted, anchor="end")
        out.append(f'<rect x="{start}" y="{y}" width="{end-start}" height="15" fill="#e5ecee"/>')
        out.append(f'<rect x="{start}" y="{y}" width="{(end-start)*choice["share"]:.2f}" height="15" fill="{color}"/>')
        txt(858, y+12, f'{choice["share"]:.1%}', 14, color, True, "end")
    out += ["</g>", "</svg>"]
    return "\n".join(out)+"\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("build/squidwards-locality"))
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows = simulate()
    result = {"provenance": "fully synthetic; no real addresses, IPs, brewery or participants",
              "seed": SEED, "primary": summarize(rows, 15), "sensitivity": summarize(rows, 10)}
    with (args.out_dir / "squidwards-locality-synthetic.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (args.out_dir / "squidwards-locality-results.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    (args.out_dir / "squidwards-locality-segments.svg").write_text(
        svg_chart(result["primary"]), encoding="utf-8")
    print(f"Wrote {len(rows):,} fictional responses, analysis and chart to {args.out_dir}")


if __name__ == "__main__":
    main()
