"""Regenerate the runnable notebook from the canonical local Python source."""
import json, re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"scripts/squidwards_factor_analysis.py").read_text(encoding="utf-8")
definitions=src.split('if __name__ == "__main__":',1)[0]
parts=re.split(r"^# %% (.+)$",definitions,flags=re.M)
def cell(kind,source,num):
    data={"cell_type":kind,"id":f"efa-{num:02}","metadata":{},"source":source.rstrip().splitlines(keepends=True)}
    if kind=="code": data.update(execution_count=None,outputs=[])
    return data
cells=[cell("markdown", """# Squidward’s Brewery: ordinal exploratory factor analysis

**All records are simulated.** This separate worked example has 12 items with five ordered response levels and 600 fixed-seed rows. The practice survey's submitted responses are not used. The prior seven-question example remains a descriptive report, not a scale.

On Colab, choose **Runtime → Run all**. No data upload, API credentials or Qualtrics account are needed. The notebook bundles the same code as `scripts/squidwards_factor_analysis.py`. Colab includes NumPy, SciPy and Matplotlib. Locally, install `requirements-factor-analysis.txt` and run `python scripts/squidwards_factor_analysis.py --out-dir build/squidwards-factor-analysis`.

Learn how to screen ordinal data, compare roots to shuffled data, fit and rotate common factors, and assess whether the same cluster pattern appears in a held-out sample. An independent real sample would still be needed to validate any construct.""",0)]
for i,(heading,code) in enumerate(zip(parts[1::2],parts[2::2]),1):
    cells += [cell("markdown","## "+heading,2*i-1),cell("code",code,2*i)]
cells.extend([
cell("markdown","## Run and view the complete report\n\nThis creates a fresh output folder and keeps the SVG figures with the report. The pairwise ordinal fits and 100 null repeats may take several seconds.",9),
cell("code",'''from IPython.display import Markdown, SVG, display
import re, shutil
out = Path(tempfile.mkdtemp(prefix="squidwards-ordinal-efa-"))
metrics = run(out)
report = format_report(metrics)
chunks = re.split(r"!\\[[^\\]]+\\]\\(\\.\\./figures/([^()]+)\\)", report)
for i, chunk in enumerate(chunks):
    if i % 2:
        display(SVG(data=(out / "figures" / chunk).read_text(encoding="utf-8")))
    elif chunk.strip():
        display(Markdown(chunk))
archive = shutil.make_archive(str(out), "zip", root_dir=out)
print(f"Report, figures, CSV and metrics ZIP: {archive}")
''',10)
])
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
    "language_info":{"name":"python","version":"3.11"},"colab":{"provenance":[]}},"nbformat":4,"nbformat_minor":5}
(ROOT/"assets/squidwards-factor-analysis.ipynb").write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
