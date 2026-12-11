#!/usr/bin/env python3
"""Validate evidence spans and aggregate codes; no model call, network, or raw text output."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import csv
from html import escape
import json
from math import ceil
from pathlib import Path
import re


def require(check, message):
    if not check:
        raise ValueError(message)


def read_comments(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == ["comment_id", "comment"], "Expected comment_id and comment columns only")
        raw = {}
        for row in reader:
            ident, content = row["comment_id"], row["comment"]
            require(ident and re.fullmatch(r"[A-Za-z0-9_-]{1,48}", ident), "Invalid pseudonymous ID")
            require(content is not None and None not in row, f"Malformed row: {ident}")
            require(ident not in raw, f"Duplicate comment ID: {ident}")
            raw[ident] = content
    return raw


def aggregate(raw, annotations, book):
    require(isinstance(annotations, dict) and annotations.get("codebook_version") == book["version"], "Codebook version mismatch")
    require(isinstance(annotations.get("records"), list), "Expected a records array")
    themes = book["theme_definitions"]
    stances = book["stance_definitions"]
    dispositions = book["dispositions"]
    nonblank = {ident for ident, value in raw.items() if value.strip()}
    seen = set()
    counts = Counter()
    theme_ids = defaultdict(set)
    stance_ids = defaultdict(set)
    action_ids = defaultdict(set)
    for rec in annotations["records"]:
        require(isinstance(rec, dict) and set(rec) == {"comment_id", "disposition", "labels"}, "Wrong record keys")
        ident, disposition, labels = rec["comment_id"], rec["disposition"], rec["labels"]
        require(isinstance(ident, str) and ident in nonblank and ident not in seen, "Unexpected, blank, or duplicate comment ID")
        require(isinstance(disposition, str) and disposition in dispositions and isinstance(labels, list), f"Invalid disposition/labels: {ident}")
        require(bool(labels) == (disposition == "coded"), f"Labels disagree with disposition: {ident}")
        seen.add(ident)
        counts[disposition] += 1
        used = set()
        for item in labels:
            require(isinstance(item, dict) and set(item) == {"theme", "stance", "evidence"}, f"Wrong annotation keys: {ident}")
            theme, stance, evidence = (item[k] for k in ("theme","stance","evidence"))
            require(isinstance(theme,str) and theme in themes and isinstance(stance,str) and stance in stances, f"Unknown theme or stance: {ident}")
            require(isinstance(evidence,str) and 0 < len(evidence.strip()) <= 240 and evidence in raw[ident], f"Evidence is not an exact source span: {ident}")
            require((theme,stance) not in used, f"Duplicate theme and stance: {ident}")
            used.add((theme,stance))
            theme_ids[theme].add(ident)
            stance_ids[theme,stance].add(ident)
            if stance in {"concern","request"}:
                action_ids[theme].add(ident)
    require(seen == nonblank, "Every nonblank comment must be accounted for exactly once")
    result = {
        "codebook_version":book["version"],"response_rows":len(raw),"nonblank_comments":len(nonblank),
        "blank_comments":len(raw)-len(nonblank),"dispositions":{k:counts[k] for k in dispositions},"themes":[]
    }
    for key, entry in themes.items():
        result["themes"].append({"code":key,"label":entry["label"],"mentioned":len(theme_ids[key]),
            "action":len(action_ids[key]),**{k:len(stance_ids[key,k]) for k in stances}})
    result["themes"].sort(key=lambda row:(-row["action"],-row["mentioned"],row["code"]))
    return result


def chart(stats):
    n=stats["nonblank_comments"]
    entries=stats["themes"]
    max_n=max([r["action"] for r in entries]+[1])
    tick=max(1,ceil(max_n/6))
    max_axis=(max_n//tick+1)*tick
    size=113+49*len(entries)
    a=[
      f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{size}" viewBox="0 0 800 {size}" role="img" aria-labelledby="ttl dsc">',
      '<title id="ttl">Which improvement themes appeared in the fictional comments?</title>',
      '<desc id="dsc">'+escape("; ".join(f"{x['label']}: {x['action']} of {n}" for x in entries))+'</desc>',
      '<rect width="100%" height="100%" rx="12" fill="#f8ecda"/>',
      '<g font-family="system-ui,sans-serif" fill="#172d4d">',
      '<text x="25" y="35" font-size="23" font-weight="700">What could the taproom improve?</text>',
      f'<text x="25" y="60" font-size="14">Distinct fictional comments with a request or concern · denominator: {n} nonblank comments</text>'
    ]
    for v in range(0,max_axis+1,tick):
        x=290+350*v/max_axis
        a.extend([f'<text x="{x:.2f}" y="84" font-size="11" text-anchor="middle">{v}</text>',
            f'<line x1="{x:.2f}" y1="91" x2="{x:.2f}" y2="{size-36}" stroke="#d7cbbb"/>'])
    for i,r in enumerate(entries):
        y=113+49*i;x=290+350*r["action"]/max_axis
        a.extend([f'<text x="25" y="{y+5}" font-size="15">{escape(r["label"])}</text>',
            f'<circle cx="{x:.2f}" cy="{y}" r="7" fill="#244c71"/>',
            f'<text x="660" y="{y+5}" font-size="15" font-weight="700">{r["action"]} / {n}</text>'])
    a.extend([f'<text x="25" y="{size-12}" font-size="12">Multiple themes can apply to a single comment. Mentions are not customers or votes.</text>','</g></svg>'])
    return "\n".join(a)+"\n"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--comments",type=Path)
    p.add_argument("--coding",type=Path)
    p.add_argument("--codebook",type=Path)
    p.add_argument("--out-dir",type=Path, required=True)
    a=p.parse_args()
    root=Path(__file__).resolve().parents[1]/"assets"
    try:
        raw=read_comments(a.comments or root/"squidwards-fictional-comments.csv")
        coding=json.loads((a.coding or root/"squidwards-comment-coding-example.json").read_text(encoding="utf-8"))
        book=json.loads((a.codebook or root/"squidwards-comment-codebook.json").read_text(encoding="utf-8"))
        require(not a.out_dir.exists() or (a.out_dir.is_dir() and not any(a.out_dir.iterdir())), "Use a fresh, empty output folder")
        stats=aggregate(raw,coding,book)
        a.out_dir.mkdir(parents=True,exist_ok=True)
        (a.out_dir/"comment-themes.json").write_text(json.dumps(stats,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (a.out_dir/"squidwards-comment-themes.svg").write_text(chart(stats),encoding="utf-8")
        print(f"Counted {stats['nonblank_comments']} nonblank comments. Aggregate JSON and SVG: {a.out_dir}")
    except (OSError,TypeError,KeyError,ValueError,csv.Error) as err:
        p.error(str(err))


if __name__=="__main__":
    main()
