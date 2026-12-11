#!/usr/bin/env python3
"""Validate a questionnaire and emit Qualtrics Advanced TXT and a review copy."""
import argparse
import json
import re
from pathlib import Path

TYPES = {"single": "MC:SingleAnswer:Vertical", "dropdown": "MC:Dropdown",
         "multi": "MC:MultipleAnswer:Vertical", "text": "TE:Essay"}
STATUSES = {"substantive", "not_sure", "not_applicable", "prefer_not_to_say"}

def need(ok, why):
    if not ok:
        raise ValueError(why)

def keys(x, required, optional=()):
    need(isinstance(x, dict) and set(required) <= set(x)
         and set(x) <= set(required) | set(optional), "Missing or unsupported object fields")

def value(s, field, multiline=False):
    need(isinstance(s, str) and bool(s.strip()), f"Empty or invalid {field}")
    need(not any(z in s for z in ("[[", "]]", "<", ">", "\r", "\0"))
         and (multiline or "\n" not in s), f"Unsupported syntax in {field}")
    return s.strip()

def build(spec):
    keys(spec, ("title", "intro", "blocks"))
    title = value(spec["title"], "title")
    intro = value(spec["intro"], "intro", True)
    need(isinstance(spec["blocks"], list) and spec["blocks"], "Missing blocks")
    imp = ["[[AdvancedFormat]]"]
    review = [f"# {title}", "", intro, "", "Status: draft; live settings unverified."]
    ids = set()
    for index, block in enumerate(spec["blocks"]):
        keys(block, ("title", "items"))
        title = value(block["title"], "block title")
        need(isinstance(block["items"], list) and block["items"], "Empty block")
        imp += [f"[[Block:{title}]]"]
        if index == 0:
            imp += ["[[Question:DB]]", spec["title"].strip(), intro, ""]
        review += ["", f"## {title}"]
        for item in block["items"]:
            keys(item, ("id", "type", "level", "prompt", "analysis"), ("choices", "verify"))
            qid, typ, level = (item[k] for k in ("id", "type", "level"))
            need(isinstance(qid, str) and re.fullmatch("[a-z][a-z0-9_]{0,39}", qid)
                 and qid not in ids, "Invalid or duplicate item ID")
            ids.add(qid)
            need(isinstance(typ, str) and typ in TYPES, f"{qid}: unsupported type")
            need(level in ({"text"} if typ == "text" else
                           {"nominal"} if typ in ("multi", "dropdown") else
                           {"nominal", "ordinal"}), f"{qid}: invalid level")
            prompt = value(item["prompt"], qid)
            verify = item.get("verify", [])
            need(isinstance(verify, list), f"{qid}: verify must be a list")
            imp += [f"[[Question:{TYPES[typ]}]]", f"[[ID:{qid}]]", prompt]
            review += ["", f"### {qid}: {prompt}", f"{typ} · {level}",
                       f"Analysis: {value(item['analysis'], 'analysis')}"]
            choices = item.get("choices", [])
            need(isinstance(choices, list) and (len(choices) >= 2 if typ != "text" else not choices),
                 f"{qid}: invalid options")
            codes, labels, ordinal, special = set(), set(), [], False
            if choices:
                imp += ["[[AdvancedChoices]]"]
            for ch in choices:
                keys(ch, ("label", "code"), ("status", "exclusive"))
                label, num = value(ch["label"], qid), ch["code"]
                status, exclusive = ch.get("status", "substantive"), ch.get("exclusive", False)
                need(type(num) is int and num > 0 and num not in codes
                     and label.casefold() not in labels, f"{qid}: duplicate or invalid choice")
                need(status in STATUSES and type(exclusive) is bool and (not exclusive or typ == "multi"),
                     f"{qid}: invalid choice settings")
                if status == "substantive":
                    need(not special, f"{qid}: place non-substantive choices last")
                    ordinal.append(num)
                else:
                    special = True
                codes.add(num)
                labels.add(label.casefold())
                imp += [f"[[Choice:{num}]]", label]
                review += [f"- {num}: {label} ({status})" + ("; make exclusive in builder" if exclusive else "")]
            need(not choices or bool(ordinal), f"{qid}: no substantive choice")
            need(level != "ordinal" or ordinal == sorted(ordinal), f"{qid}: ordinal codes out of order")
            for check in verify:
                review += [f"- Verify before launch: {value(check, 'builder check')}"]
            imp += [""]
    return "\n".join(imp) + "\n", "\n".join(review) + "\n"

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec", type=Path)
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args()
    try:
        txt, review = build(json.loads(args.spec.read_text(encoding="utf-8-sig")))
        args.out_dir.mkdir(parents=True, exist_ok=True)
        (args.out_dir / "survey-import.txt").write_text(txt, encoding="utf-8")
        (args.out_dir / "survey-review.md").write_text(review, encoding="utf-8")
    except (ValueError, OSError, TypeError) as err:
        ap.error(str(err))

if __name__ == "__main__":
    main()
