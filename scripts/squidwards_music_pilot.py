#!/usr/bin/env python3
"""Exact paired randomization test for the fictional live-music pilot."""
import argparse
import csv
from itertools import product
import json
from pathlib import Path
from statistics import mean

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", type=Path, required=True)
    dest = ap.parse_args().out_dir
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        ap.error("choose a fresh, empty output directory")
    inp = Path(__file__).resolve().parents[1] / "assets/squidwards-music-pilot-pairs.csv"
    with inp.open(encoding="utf-8", newline="") as f:
        rows = [{k:int(v) for k,v in row.items()} for row in csv.DictReader(f)]
    assert len(rows) == len({r["pair"] for r in rows}) == 8
    delta = [r["music_local_weeklies"]-r["usual_local_weeklies"] for r in rows]
    total = [r["music_total_guests"]-r["usual_total_guests"] for r in rows]
    null = [sum(s*d for s,d in zip(signs,delta)) for signs in product((-1,1),repeat=len(delta))]
    extreme = sum(d >= sum(delta) for d in null)
    # Pre-specified one-sided sharp null: treatment changes no night's outcome.
    metrics = dict(pairs=len(rows), local_weeklies_delta=delta, mean_local_weekly_lift=mean(delta),
                   one_sided_exact_p=extreme/len(null), equally_extreme_assignments=extreme,
                   assignments=len(null), mean_total_lift=mean(total), show_cost=240,
                   contribution_per_incremental_guest=8, break_even_extra_guests=30,
                   modeled_incremental_margin=mean(total)*8-240)
    ticks = "".join(f'<line x1="{370+t*25}" x2="{370+t*25}" y1="104" y2="355" stroke="#d4dee6"/><text x="{370+t*25}" y="380" text-anchor="middle">{t:+d}</text>'
                    for t in (-2,0,2,4,6,8,10,12))
    body=[]
    for i,d in enumerate(delta):
        y=117+i*31
        x=370+d*25
        body.append(f'<text x="29" y="{y+5}">Pair {i+1}</text><line x1="370" x2="{x}" y1="{y}" y2="{y}" stroke="#76aeba" stroke-width="4"/><circle cx="{x}" cy="{y}" r="6" fill="#005e62"/><text x="{x+10}" y="{y+5}" font-weight="700">{d:+d}</text>')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="423" viewBox="0 0 840 423" role="img" aria-labelledby="title desc">'
         f'<title id="title">Did music bring in nearby weekly visitors?</title><desc id="desc">Pairs 1 through 8: {delta}. '
         f'Average lift {mean(delta):.2f} guests per show night.</desc>'
         f'<rect width="840" height="423" rx="12" fill="#f7f9fc"/><g font-family="system-ui,sans-serif" font-size="16" fill="#172d4d">'
         f'<text x="28" y="38" font-size="26" font-weight="700">Did music bring in nearby weekly visitors?</text>'
         f'<text x="28" y="70" font-size="16">Fictional paired pilot · average lift {mean(delta):+.2f} local weekly guests per night</text>'
         f'{ticks}<line x1="370" x2="370" y1="104" y2="355" stroke="#60738a"/>{"".join(body)}'
         f'<text x="520" y="407" text-anchor="middle">Music night minus usual night (guests)</text></g></svg>')
    dest.mkdir(parents=True, exist_ok=True)
    (dest/"squidwards-music-pilot-results.json").write_text(json.dumps(metrics,indent=2)+"\n",encoding="utf-8")
    (dest/"squidwards-music-pilot-pairs.svg").write_text(svg,encoding="utf-8")
    print(json.dumps(metrics))

if __name__ == "__main__":
    main()
