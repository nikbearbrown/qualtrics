#!/usr/bin/env python3
"""Run the bundled fictional brewery walkthrough locally; no accounts or dependencies."""
import argparse
import json
import shutil
from collections import Counter
from pathlib import Path
from analyze_export import dots, NORMAL, TRUE, read_export, suppress, pct, report, markdown, write_charts

# Worked example only: two defined comparisons on the synthetic fixture.
# The general-purpose notebook does not automatically profile private subgroups.
def worked_comparisons(path, destination, plan):
    eligible = [row for _, row in read_export(path, plan.get("header_rows", 3))
                if row["Status"].lower() in NORMAL and row["Finished"].lower() in TRUE]
    valid_codes = {q["id"]: set(q["options"]) for q in plan["items"] if q["type"] == "single"}
    labels = next(q["options"] for q in plan["items"] if q["id"] == "visits")
    specs = [
        ("mix-by-frequency", "Preference for a mix of new and familiar options", "experience", {"2"}),
        ("snacks-by-frequency", "Snacks rated very or extremely important", "snacks", {"4","5"}),
    ]
    outcome = []
    for name, title, item, positive in specs:
        rows = []
        for code, meta in labels.items():
            values = [row[item] for row in eligible if row["visits"] == code and row[item] in valid_codes[item]]
            yes = sum(v in positive for v in values)
            rows.append({"label":meta["label"],"n":len(values),"positive":yes,"other":len(values)-yes})
        threshold = plan["minimum_cell"]
        if any(r["n"] < threshold for r in rows) or suppress([r[k] for r in rows for k in ("positive","other")],threshold):
            outcome.append({"id":name,"title":title,"withheld":True})
            continue
        chart = dots(title, "Share within each visit-frequency group · denominator shown in row label",
          [(f'{r["label"]} (n={r["n"]})',pct(r["positive"],r["n"])) for r in rows],"%",100,(0,25,50,75,100))
        (destination / "charts" / f"{name}.svg").write_text(chart,encoding="utf-8")
        outcome.append({"id":name,"title":title,"rows":rows})
    return outcome

def comparison_markdown(comparisons, chart_base="charts"):
    t = ["## Exploratory comparisons",
         "",
         "These two comparisons use finished records with valid answers to both questions. The percentages are within visit-frequency groups, not shares of the entire sample. No weighting, significance tests, or causal claims are used."]
    for c in comparisons:
        t += ["",f'### {c["title"]}',""]
        if c.get("withheld"):
            t += ["Withheld under the small-cell rule."]
            continue
        t += [f'![Share by visit-frequency group]({chart_base}/{c["id"]}.svg)',"",
              "| Visit frequency | Valid n | Selected or top-two | Other valid answers | Share |",
              "| --- | ---: | ---: | ---: | ---: |"]
        for row in c["rows"]:
            t += [f'| {row["label"]} | {row["n"]} | {row["positive"]} | {row["other"]} | {pct(row["positive"],row["n"]):.1f}% |']
    return "\n".join(t)+"\n"

def verify_demo_geography(path, threshold):
    # Recompute the releasable regional counts; reuse only the checked map geometry/artifact.
    counts = Counter(row["NetworkRegionDemo"] for _,row in read_export(path,3)
                     if row["Status"].lower() in NORMAL and row["Finished"].lower() in TRUE
                     and row["NetworkRegionDemo"] in {"CT", "MA", "NH", "RI"})
    return {region:n for region,n in sorted(counts.items()) if n>=threshold}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    dest = parser.parse_args().out_dir
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.error("choose a fresh, empty output folder")
    assets = Path(__file__).resolve().parents[1] / "assets"
    source = assets / "squidwards-fictional-export.csv"
    plan = json.loads((assets / "squidwards-analysis-plan.json").read_text())
    results = report(source, plan)
    dest.mkdir(parents=True, exist_ok=True)
    chart_dir = dest / "charts"
    charts = write_charts(results, chart_dir)
    results_md = markdown(results, charts)
    compared = worked_comparisons(source, dest, plan)
    released = verify_demo_geography(source, plan["minimum_cell"])
    if released != {"CT":21,"MA":42,"RI":15}:
        raise ValueError("bundled map values no longer match the released regions")
    for filename in ("fictional-network-origin-new-england.svg", "fictional-network-origin.svg"):
        shutil.copy2(assets / filename, chart_dir / filename)
    results_md = results_md.replace("## How the survey was taken",
        comparison_markdown(compared) + "\n## How the survey was taken", 1)
    shutil.copy2(assets.parent / "figures" / "squidwards-huntington-travel-time.svg",
                 chart_dir / "squidwards-huntington-travel-time.svg")
    results_md += ("\n### Local customer catchment: Huntington Avenue\n\n"
        "![Simulated travel-time bands](charts/squidwards-huntington-travel-time.svg)\n\n"
        "In a separate fictional teaching dataset, 1,440/1,800 (80%) are within 15 minutes "
        "of the Huntington Avenue site next to Northeastern. This is not estimated from IP.\n"
        "\n### Optional metadata: approximate network origin\n\n"
        "![New England detail](charts/fictional-network-origin-new-england.svg)\n\n"
        "[Zoom out to the full contiguous U.S. map](charts/fictional-network-origin.svg). "
        "Zero known-state records in this fictional example were outside New England.\n")
    for name, data in (("aggregate-results",results), ("worked-comparisons",compared), ("released-regions",released)):
        (dest / f"{name}.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    (dest / "survey-report.md").write_text(results_md, encoding="utf-8")
    print(f"Report, aggregates, and figures: {dest}")


if __name__ == "__main__":
    main()
