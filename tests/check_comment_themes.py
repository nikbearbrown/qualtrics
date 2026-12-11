"""Verify the packaged thematic demo, including a tampered evidence case."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from aggregate_comment_themes import aggregate, chart, read_comments
a=root/'assets'
raw=read_comments(a/'squidwards-fictional-comments.csv')
book=json.loads((a/'squidwards-comment-codebook.json').read_text())
draft=json.loads((a/'squidwards-comment-coding-example.json').read_text())
want=json.loads((a/'squidwards-comment-theme-results.json').read_text())
stats=aggregate(raw,draft,book)
assert stats==want
assert stats["response_rows"]==40 and stats["nonblank_comments"]==38 and stats["blank_comments"]==2
assert stats["dispositions"]=={"coded":35,"unclear":1,"nonfeedback":2}
themes={r["code"]:r for r in stats["themes"]}
assert themes["events"]["request"]+themes["events"]["concern"]==6
assert themes["events"]["action"]==5
assert themes["menu"]["mentioned"]==11 and themes["menu"]["action"]==6
assert not any(r["comment_id"]=='FC035' and r["labels"] for r in draft["records"])
assert draft["records"][34]["disposition"]=="nonfeedback"
result_chart=chart(stats)
ET.fromstring(result_chart)
assert result_chart==(root/'figures/squidwards-comment-themes.svg').read_text()
assert all(content not in result_chart for content in raw.values() if content)
def must_reject(patch):
    inv=deepcopy(draft)
    patch(inv)
    try:
        aggregate(raw,inv,book)
    except ValueError:
        return
    raise AssertionError("Invalid annotations were accepted")
must_reject(lambda v:v["records"][0]["labels"][0].update(evidence="Invented phrase"))
must_reject(lambda v:v["records"].append(v["records"][0]))
must_reject(lambda v:v["records"].pop())
must_reject(lambda v:v["records"][0]["labels"].append(v["records"][0]["labels"][0]))
must_reject(lambda v:v.update(codebook_version="wrong"))
print("Passed synthetic fixture, mixed stances, deduplication, output equality, prompt-injection example, and malformed-output checks.")
