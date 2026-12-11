#!/usr/bin/env python3
"""Produce aggregate-only tables and a Markdown report from a confirmed Qualtrics export."""
import argparse
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import median

NORMAL = {"0", "ip address", "16", "offline"}
PREVIEW = {"1", "survey preview", "2", "survey test", "17", "offline preview", "256", "synthetic"}
TRUE, FALSE = {"1", "true", "yes"}, {"0", "false", "no"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def pct(n, d):
    return round(100 * n / d, 1) if d else None

def percentile(values, p):
    v = sorted(values)
    k = (len(v) - 1) * p
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)

def read_export(path, header_rows):
    with path.open(encoding="utf-8-sig", newline="") as fp:
        reader = csv.reader(fp, delimiter="\t" if path.suffix.lower() in {".tsv", ".tab"} else ",", strict=True)
        h = next(reader, [])
        require(h and all(h) and len(h) == len(set(h)), "Missing, blank, or duplicate field headers")
        if header_rows == 3:
            h2, h3 = next(reader, []), next(reader, [])
            # Confirm the Qualtrics ImportId row before discarding rows.
            require(len(h2) == len(h3) == len(h) and any('"ImportId"' in v for v in h3),
                    "Qualtrics metadata not confirmed; use header_rows: 1 only for an explicitly trimmed export")
        for i, row in enumerate(reader, header_rows + 1):
            if not row:
                continue
            require(len(row) == len(h), f"Row {i} has a different width than the header")
            yield h, dict(zip(h, (v.strip() for v in row)))

def suppress(cells, k):
    # This hides the entire partition, avoiding an obvious complements leak.
    return any(0 < n < k for n in cells)

def metadata_audit(path, header_rows, threshold, status_col, finished_col, duration_col):
    """Report safe operational aggregates only; never expose timestamp, IP, or device strings."""
    progress, channel, language, last_step, completion = (Counter() for _ in range(5))
    durations = {"finished": [], "unfinished": [], "flag unknown": []}
    available = set()
    import re
    known_channels = {"anonymous", "email", "personal", "social", "qr", "offline",
                      "sms", "mobile", "intercept"}
    for h, row in read_export(path, header_rows):
        available.update(name for name in ("StartDate","EndDate","RecordedDate","Progress",
                         "DistributionChannel","UserLanguage","LastSeenQuestions","LastSeenFlowID",
                         "LocationLatitude","LocationLongitude","IPAddress") if name in h and row.get(name))
        if row.get(status_col,"").lower() not in NORMAL:
            continue
        flag = row.get(finished_col,"").lower()
        key = "finished" if flag in TRUE else "unfinished" if flag in FALSE else "flag unknown"
        completion[key] += 1
        if duration_col:
            try:
                duration = float(row.get(duration_col,""))
                if math.isfinite(duration) and duration >= 0:
                    durations[key].append(duration)
            except ValueError:
                pass
        if "Progress" in h:
            try:
                v=float(row.get("Progress",""))
                if not 0 <= v <= 100:
                    label="unknown"
                elif v==100: label="100%"
                elif v>=75: label="75–<100%"
                elif v>=50: label="50–<75%"
                elif v>=25: label="25–<50%"
                else: label="<25%"
            except ValueError:
                label="unknown"
            progress[label]+=1
        if "DistributionChannel" in h:
            ch=row.get("DistributionChannel","").lower()
            channel[ch if ch in known_channels else "other or missing"]+=1
        if "UserLanguage" in h:
            lang=row.get("UserLanguage","")
            language[lang if re.fullmatch(r"[A-Za-z]{2,3}(?:[-_][A-Za-z]{2,4})?",lang) else "other or missing"]+=1
        if key=="unfinished" and "LastSeenFlowID" in h:
            step=row.get("LastSeenFlowID","")
            last_step[step if re.fullmatch(r"FL_\d+",step) else "other or missing"]+=1
    result={"available_fields": sorted(available),
            "basis": "Normal/offline response records, including unfinished records. Finished can include early exits."}
    for name,c in [("completion",completion),("progress_bands",progress),("channel",channel),
                   ("language",language),("unfinished_last_seen_flow",last_step)]:
        result[name]=dict(c) if c and not suppress(c.values(),threshold) else None
    result["elapsed_by_finished_flag"]={}
    for key, dt in durations.items():
        if len(dt)>=threshold and not suppress([completion[key]-len(dt)],threshold):
            result["elapsed_by_finished_flag"][key]={"n":len(dt),"median_s":round(median(dt),2),
              "p25_s":round(percentile(dt,.25),2),"p75_s":round(percentile(dt,.75),2)}
    return result
def report(path, plan):
    cfg = plan.get("metadata", {})
    require(plan.get("header_rows", 3) in {1, 3}, "header_rows must be 1 or 3")
    k = plan.get("minimum_cell", 5)
    require(type(k) is int and k >= 2, "minimum_cell must be an integer >= 2")
    rid, status, finished = (cfg.get(f, d) for f, d in
                             (("id", "ResponseId"), ("status", "Status"), ("finished", "Finished")))
    duration = cfg.get("duration", "Duration (in seconds)")
    sentinels = plan.get("missing_codes", {})
    require(isinstance(sentinels, dict) and all(isinstance(s, str) and s and
            v in {"seen_skipped", "not_shown", "breakoff"} for s, v in sentinels.items()),
            "Invalid missing_codes map")
    items = plan["items"]
    require(isinstance(items, list) and items and len({q["id"] for q in items}) == len(items), "Invalid item list")
    cols = {rid, status, finished} | ({duration} if duration else set())
    for q in items:
        require(q["type"] in {"single", "multi", "text"}, "Unsupported report item type")
        if q["type"] == "multi":
            require(len(q["options"]) >= 2, "Provide the observed, split multi-select columns")
            cols |= set(q["options"].values())
            require(q.get("all_false", "unknown") in {"unknown", "seen_skipped", "answered_empty"},
                    "Invalid all_false policy for multi-select item")
            if q.get("exclusive"):
                require(set(q["exclusive"]) <= set(q["options"]), "Unmapped exclusive label")
        else:
            cols.add(q["column"])
        if q["type"] == "single":
            require(q["options"] and not set(q["options"]) & set(sentinels), "Overlapping choice and missing codes")
            require(all(x.get("status", "substantive") in
                        {"substantive", "not_sure", "not_applicable", "prefer_not_to_say"} for x in q["options"].values()),
                    "Unrecognized response role")
    seen, complete, exclusions, quality, durations = set(), [], Counter(), Counter(), []
    for headers, row in read_export(path, plan.get("header_rows", 3)):
        missing = cols - set(headers)
        require(not missing, "Missing columns from codebook: " + ", ".join(sorted(missing)))
        st = row[status].lower()
        if st in PREVIEW:
            exclusions["preview_test_or_synthetic"] += 1
            continue
        if st not in NORMAL:
            exclusions["other_or_unknown_status"] += 1
            continue
        if row[finished].lower() not in TRUE:
            exclusions["incomplete_or_unknown"] += 1
            continue
        require(row[rid] and row[rid] not in seen, "Blank or duplicate ResponseId among eligible rows")
        seen.add(row[rid])
        complete.append({k: row[k] for k in cols - {rid, status, finished}})
        if duration:
            try:
                dt = float(row[duration])
                require(math.isfinite(dt) and dt >= 0, "Invalid duration")
                durations.append(dt)
            except ValueError:
                quality["invalid_or_missing_duration"] += 1

    n = len(complete)
    require(n > 0, "No eligible finished responses; no report produced")
    out = {"title": plan["title"], "version": plan.get("survey_version", "Unspecified"),
           "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "eligible_records": None,
           "method": "Finished normal/offline records; counts are records, not necessarily unique attendees.",
           "excluded": None, "duration": None, "response_rate": None, "items": []}
    if n < k:
        out["withheld"] = True
        return out
    out["eligible_records"] = n
    out["metadata"] = metadata_audit(path, plan.get("header_rows", 3), k, status, finished, duration)
    out["excluded"] = None if suppress(exclusions.values(), k) else dict(exclusions)
    if duration and len(durations) >= k and not suppress(quality.values(), k):
        dt = {"valid_n": len(durations), "missing_or_invalid_n": n - len(durations),
              "median_s": round(median(durations), 2),
              "p25_s": round(percentile(durations, .25), 2),
              "p75_s": round(percentile(durations, .75), 2)}
        bins = [sum(a <= t < b for t in durations) for a, b in
                [(0, 60), (60, 300), (300, 600), (600, 1800), (1800, 3600),
                 (3600, 86400), (86400, math.inf)]]
        dt["bands"] = None if suppress(bins, k) else dict(zip(
            ["<1 minute", "1–<5 minutes", "5–<10 minutes", "10–<30 minutes", "30–<60 minutes",
             "1–<24 hours", "24 hours or more"], bins))
        out["duration"] = dt
    att = plan.get("attendees")
    if att is not None:
        require(type(att) is int and att > 0, "Attendee count must be a positive integer")
    if (att and n <= att and plan.get("comparable_attendee_frame") is True and
            plan.get("one_response_per_attendee_verified") is True and not suppress([att - n], k)):
        out["response_rate"] = {"attendees": att, "percent": pct(n, att)}

    for q in items:
        typ, counts, gaps = q["type"], Counter(), Counter()
        opts = q.get("options", {})
        valid = 0
        for row in complete:
            if typ == "multi":
                values = {label: row[c] for label, c in opts.items()}
                actual = [v for v in values.values() if v]
                marked_missing = {sentinels[v] for v in actual if v in sentinels}
                picks = [key for key, v in values.items() if v.lower() in TRUE]
                if not actual:
                    gaps["blank_unspecified"] += 1
                elif marked_missing and not picks and len(marked_missing) == 1 and all(v in sentinels for v in actual):
                    gaps[next(iter(marked_missing))] += 1
                elif any(v.lower() not in TRUE | FALSE for v in actual) or (not picks and not all(values.values())):
                    gaps["unknown_or_ambiguous"] += 1
                elif not picks and q.get("all_false", "unknown") != "answered_empty":
                    policy = q.get("all_false", "unknown")
                    gaps["seen_skipped" if policy == "seen_skipped" else "unknown_or_ambiguous"] += 1
                elif len(picks) > 1 and set(picks).intersection(q.get("exclusive", [])):
                    gaps["conflicting_exclusive"] += 1
                else:
                    valid += 1
                    counts.update(picks)
            else:
                v = row[q["column"]]
                if not v:
                    gaps["blank_unspecified"] += 1
                elif v in sentinels:
                    gaps[sentinels[v]] += 1
                elif typ == "text":
                    valid += 1
                elif v not in opts:
                    gaps["unknown_recode"] += 1
                else:
                    role = opts[v].get("status", "substantive")
                    if role == "substantive":
                        counts[v] += 1
                        valid += 1
                    else:
                        gaps[role] += 1
        risks = list(gaps.values()) + ([valid] if typ == "text" else list(counts.values()))
        if typ == "multi":
            risks += [valid] + [valid - counts[key] for key in opts]
        info = {"id": q["id"], "prompt": q["prompt"], "type": typ, "withheld": suppress(risks, k)}
        if not info["withheld"]:
            info.update(valid_n=valid, missing=dict(gaps))
            if typ != "text":
                info["choices"] = [{"label": opts[key]["label"] if typ == "single" else key,
                                    "n": counts[key], "percent": pct(counts[key], valid)}
                                   for key in opts if typ == "multi" or opts[key].get("status", "substantive") == "substantive"]
        out["items"].append(info)
    return out

def figure(title, subtitle, height, body):
    from html import escape
    title, subtitle = escape(title), escape(subtitle)
    markup = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title><desc id="desc">{subtitle} Exact values are listed in the accompanying report.</desc>',
        '<rect width="100%" height="100%" rx="12" fill="#f7f9fc"/>',
        '<g font-family="system-ui,sans-serif" fill="#182c42" font-size="15">',
        f'<text x="26" y="34" font-size="22" font-weight="700">{title}</text>',
        f'<text x="26" y="61" fill="#40536b">{subtitle}</text>',
        *body, '</g></svg>']
    return "\n".join(markup) + "\n"


def dots(title, subtitle, rows, unit, maximum, ticks):
    from html import escape
    from textwrap import wrap
    x, width = 320, 376
    end = 89
    body = []
    for label, value in rows:
        lines = wrap(str(label), 32) or [""]
        middle = end + max(14, len(lines) * 10)
        length = x + width * value / maximum
        for j, line in enumerate(lines):
            y = middle + 5 + round((j - (len(lines) - 1) / 2) * 18)
            body.append(f'<text x="26" y="{y}">{escape(line)}</text>')
        body.extend([
            f'<line x1="{x}" x2="{length:.2f}" y1="{middle}" y2="{middle}" stroke="#87babc" stroke-width="3"/>',
            f'<circle cx="{length:.2f}" cy="{middle}" r="6" fill="#005e62"/>',
            f'<text x="{length + 13:.2f}" y="{middle + 5}" font-weight="700">{value:g}{unit}</text>'])
        end += max(39, len(lines) * 18 + 17)
    grid = []
    for tick in ticks:
        at = x + width * tick / maximum
        grid += [f'<line x1="{at}" x2="{at}" y1="80" y2="{end}" stroke="#d0dae5"/>',
                 f'<text x="{at}" y="{end + 24}" text-anchor="middle" fill="#40536b">{tick:g}{unit}</text>']
    return figure(title, subtitle, end + 45, grid + body)


def completion_chart(completion):
    from html import escape
    keys = ("finished", "unfinished", "flag unknown")
    colors = ("#005e62", "#a34e0e", "#485b76")
    total = sum(completion.values())
    body, left = [], 26
    for label, color in zip(keys, colors):
        count = completion.get(label, 0)
        if not count:
            continue
        w = 788 * count / total
        body.append(f'<rect x="{left:.2f}" y="85" width="{w:.2f}" height="30" fill="{color}"/>')
        left += w
    y = 145
    for label, color in zip(keys, colors):
        if label not in completion:
            continue
        count = completion[label]
        body += [f'<rect x="26" y="{y-13}" width="14" height="14" rx="2" fill="{color}"/>',
                 f'<text x="51" y="{y}">{escape(label.capitalize())}: {count} ({pct(count, total):g}%)</text>']
        y += 26
    return figure("How many records were marked Finished?", f"Normal or offline response records · n = {total}", y + 6, body)


def timing_chart(timings):
    from html import escape
    peak = max(row["p75_s"] for row in timings.values())
    magnitude = 10 ** math.floor(math.log10(peak / 4)) if peak else 1
    step = next(k * magnitude for k in (1, 2, 5, 10) if k * magnitude >= peak / 4)
    maximum = 4 * step
    x, width, base = 220, 542, 88
    scale = lambda s: x + width * s / maximum
    end = base + 66 * len(timings)
    body = []
    for i in range(5):
        v, at = i * step, scale(i * step)
        body += [f'<line x1="{at}" x2="{at}" y1="78" y2="{end}" stroke="#d0dae5"/>',
                 f'<text x="{at}" y="{end + 24}" text-anchor="middle">{v:g} s</text>']
    for i, (label, row) in enumerate(timings.items()):
        y = base + i * 66 + 17
        lo, mid, hi = (row[k] for k in ("p25_s", "median_s", "p75_s"))
        body += [f'<text x="26" y="{y + 5}">{escape(label.capitalize())} · n = {row["n"]}</text>',
                 f'<line x1="{scale(lo):.2f}" x2="{scale(hi):.2f}" y1="{y}" y2="{y}" stroke="#548c99" stroke-width="5"/>',
                 f'<circle cx="{scale(mid):.2f}" cy="{y}" r="6" fill="#005e62"/>',
                 f'<text x="{x}" y="{y + 24}" fill="#40536b">{lo:g} / {mid:g} / {hi:g} s</text>']
    return figure("How long was the survey open?", "Recorded elapsed time · dot: median · line: 25th to 75th percentile", end + 42, body)


def write_charts(results, dest):
    """Build figures strictly from already released cells. Return figure keys used in Markdown."""
    dest.mkdir(parents=True, exist_ok=True)
    charts = {}
    for i, item in enumerate(results["items"]):
        choices = item.get("choices")
        if item["withheld"] or not choices or not item.get("valid_n"):
            continue
        unit = "Share selecting an option" if item["type"] == "multi" else "Distribution of answers"
        charts[f"item-{i+1}"] = dots(
            unit, f'Valid answers: n = {item["valid_n"]} · percent of valid item responses',
            [(c["label"], c["percent"]) for c in choices], "%", 100, (0,25,50,75,100))
    meta = results.get("metadata", {})
    if meta.get("completion"):
        charts["completion"] = completion_chart(meta["completion"])
    if meta.get("elapsed_by_finished_flag"):
        charts["elapsed-time"] = timing_chart(meta["elapsed_by_finished_flag"])
    if meta.get("progress_bands"):
        bands = meta["progress_bands"]
        order = ("<25%", "25–<50%", "50–<75%", "75–<100%", "100%", "unknown")
        total = sum(bands.values())
        charts["progress"] = dots("How far did records progress?", f"Normal or offline response records · n = {total}",
                                 [(k, pct(bands[k], total)) for k in order if k in bands],
                                 "%", 100, (0,25,50,75,100))
    for name, svg in charts.items():
        (dest / f"{name}.svg").write_text(svg, encoding="utf-8")
    return set(charts)


def chart_block(key, charts, base, alt):
    return ["", f"![{alt}]({base}/{key}.svg)", ""] if key in charts else []


def markdown(r, charts=(), chart_base="charts"):
    t = [f"# {r['title']}", "", f"Survey version: {r['version']}", "", r["method"], "",
         f"Source SHA-256: `{r['source_sha256']}`"]
    if r.get("withheld"):
        return "\n".join(t + ["", "Results withheld: fewer eligible records than the disclosure threshold.", ""])
    exclusions = r["excluded"]
    d = r["duration"]
    t += ["", "### Coverage and quality", f"- Eligible finished response records: {r['eligible_records']}.",
          "- Exclusions: " + (", ".join(f"{key.replace('_',' ')}: {v}" for key,v in exclusions.items())
                              if exclusions else "none observed" if exclusions == {} else "withheld for small counts") + "."]
    a = r["response_rate"]
    if a:
        t += [f"- Response rate: {a['percent']}% (verified attendance denominator: {a['attendees']})."]
    else:
        t += ["- Response rate not reported: comparable attendance and one response per attendee were not established or a count was withheld."]
    t += ["", "### Burden", "Durations measure elapsed time, not necessarily active time. No responses were excluded based on elapsed time."]
    t += chart_block("elapsed-time", charts, chart_base, "Median elapsed time and the middle half of durations, by completion flag.")
    if d:
        t += [f"- Valid durations: {d['valid_n']}; missing or invalid: {d['missing_or_invalid_n']}.",
              f"- Median: {d['median_s']} s; 25th percentile: {d['p25_s']} s; 75th percentile: {d['p75_s']} s.",
              "- Duration bands: " + (", ".join(f"{key}: {v}" for key,v in d["bands"].items()) if d["bands"] else "withheld for small counts") + "."]
    else:
        t += ["- Timing unavailable or withheld."]
    m = r.get("metadata", {})
    if m:
        t += ["", "### Completion, progress and distribution", m["basis"]]
        t += chart_block("completion", charts, chart_base, "Counts and shares of normal or offline records by Finished flag.")
        t += chart_block("progress", charts, chart_base, "Share of normal or offline records in each released survey progress band.")
        if m["available_fields"]:
            t += ["- Operational fields present: " + ", ".join(m["available_fields"]) + "."]
        for key in ("completion", "progress_bands", "channel", "language", "unfinished_last_seen_flow"):
            if m.get(key):
                t += ["- "+key.replace("_"," ").capitalize()+": "+", ".join(f"{a}: {b}" for a,b in m[key].items())+"."]
        for name, timing in m.get("elapsed_by_finished_flag",{}).items():
            t += [f"- {name.capitalize()}: median {timing['median_s']} s (P25 {timing['p25_s']} s; P75 {timing['p75_s']} s); timing n={timing['n']}."]
        t += ["Rows or categories with inadequate disclosure-safe evidence are omitted. IP geography does not establish device type or residence."]
    t += ["", "## What people answered", "Percentages use each item's valid denominator. Multi-select percentages can exceed 100% in total."]
    for i, q in enumerate(r["items"]):
        t += ["", f"### {q['id']}: {q['prompt']}"]
        if q["withheld"]:
            t += ["Withheld: small counts could identify respondents."]
            continue
        t += [f"Valid responses: {q['valid_n']}."]
        t += chart_block(f"item-{i+1}", charts, chart_base, "Percentage of valid item responses by choice; exact counts follow.")
        if q["missing"]:
            t += ["Non-substantive or missing: " + ", ".join(f"{key.replace('_',' ')} ({v})" for key,v in q["missing"].items()) + "."]
        for c in q.get("choices", []):
            t += [f"- {c['label']}: {c['n']}" + (f" ({c['percent']}%)" if c["percent"] is not None else "")]
        if q["type"] == "text":
            t += ["Comments counted, not copied or interpreted by the script."]
    t += ["", "### Interpretation and follow-up",
          "These results describe respondents, not all attendees. Self-reported understanding and intention do not measure skill gain or later behavior.",
          "Review meaningful missingness, changes from earlier waves, and potential nonresponse. Add evidence-backed actions and limitations before circulating.",
          "Recheck disclosure risk across other releases or tables; small-cell suppression alone does not establish anonymity.", ""]
    meta = t.index("### Coverage and quality")
    answers = t.index("## What people answered")
    return "\n".join(t[:meta]+t[answers:]+["## How the survey was taken",""]+t[meta:answers]+[""])

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("export", type=Path)
    ap.add_argument("plan", type=Path)
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args()
    try:
        r = report(args.export, json.loads(args.plan.read_text(encoding="utf-8-sig")))
        require(not args.out_dir.exists() or (args.out_dir.is_dir() and not any(args.out_dir.iterdir())),
                "Choose a fresh, empty output directory to avoid packaging charts from an earlier run")
        args.out_dir.mkdir(parents=True, exist_ok=True)
        (args.out_dir / "aggregate-results.json").write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        charts = write_charts(r, args.out_dir / "charts")
        (args.out_dir / "survey-report.md").write_text(markdown(r, charts), encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as err:
        ap.error(str(err))

if __name__ == "__main__":
    main()
