# Qualtrics

An installable skill that takes you from a survey brief to an importable Qualtrics draft, then from a response export to a reproducible, illustrated report. It does not publish the survey or access your account automatically.

**Start here:** Install the skill, give it your Qualtrics export and questionnaire, and run the analysis locally. You do not need Colab for the analysis.

[Full Squidward’s Brewery example](references/squidwards-brewery-example.md) · [PDF report](reports/squidwards-brewery-report.pdf) · [Take the live practice survey](https://neu.co1.qualtrics.com/jfe/form/SV_ai0idZLWYRMhnHo)

## 1. Install the skill

**Claude in the browser:** Download [qualtrics-skill.zip](downloads/qualtrics-skill.zip) and upload it from Claude’s Plugins or Customize area. In the Customize interface use **Skills → + → Create skill → Upload a skill**. Enable the skill. Your account or organization must permit custom skills and code execution. [Claude’s installation guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

**Claude Code:** Clone the repo as a personal skill, then use `/qualtrics` or describe the task. If an installation already exists, update it rather than overwriting your edits.

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/nikbearbrown/qualtrics.git ~/.claude/skills/qualtrics
```

**Codex or another coding assistant:** Clone or unzip the repository into a local workspace. Open that folder in the assistant and ask it to follow [SKILL.md](SKILL.md). Keep the supporting folders beside it. This approach does not require a client-specific skill installer.

```bash
git clone https://github.com/nikbearbrown/qualtrics.git
cd qualtrics
```

You can use the Python 3 scripts directly without an AI assistant. The import and analysis scripts use the Python standard library.

## 2. Describe or upload the survey

Tell the assistant what you want to learn, who will answer, and what decision the results will support. Or attach your existing questionnaire, draft, or codebook. Upload only material you're authorized to share. For example:

> Build a three-minute feedback survey for attendees of a university AI workshop. I want to know how useful the material was and what blocked participation. Audit it, explain the changes, and give me a Qualtrics Advanced TXT file. Do not publish anything.

The skill checks wording, length, order, question controls, response options, and privacy. It returns a review with reasons, an editable instrument JSON, and **`survey-import.txt`**. The TXT imports the questions, not all account-specific settings.

```bash
python3 scripts/build_import.py assets/squidwards-survey.json --out-dir build/squidwards-survey
```

**Optional design input:** Attach a `design.md` for a separate Look & Feel checklist. Start from [the template](assets/survey-design-example.md) and choose the brewery palette or the [Northeastern preset](references/qualtrics-design.md). The questionnaire TXT does not carry the theme.

## 3. Sign in to Northeastern Qualtrics and import

Start at [Northeastern’s Qualtrics portal](https://qualtrics.northeastern.edu/) and choose **Log In to Qualtrics**, or use the [direct Northeastern sign-in](https://neu.co1.qualtrics.com/homepage/ui). Current Northeastern faculty, staff, and students can access it through their university account. See [Northeastern survey access guidance](https://uds.northeastern.edu/survey-research/survey-tools/) and the [institutional Qualtrics policy](https://qualtrics.northeastern.edu/qualtrics-policy/) for account access, sensitive data, and any approvals needed before fielding a survey.

Create a new blank Survey project. In the survey editor, choose **Tools → Import/Export → Import survey** and select the Advanced TXT. Check the [import and preview checklist](references/qualtrics-import.md). In the builder verify skip logic, required answers, exclusive choices, privacy and accessibility; preview on desktop and phone. Publish only after review. The downloadable instrument is for practicing import and preview. Use the separate live practice form below if you want to submit invented answers.

## 4. Turn the export into a report

In Qualtrics, open **Data & Analysis → Export & Import → Export Data**. Download a CSV with the confirmed export options and pair it with the survey version and an [analysis plan](assets/squidwards-analysis-plan.json). For checkbox questions, split the choices into columns and verify how skipped groups are represented; do not treat a skipped group as an explicit None. Use a fresh output folder and a machine approved for the sensitivity of your data. Never put real respondent rows or credentials into the public example.

> Analyze this authorized Qualtrics CSV using the attached questionnaire and codebook. Give me a full report with inline charts, exact question wording and denominators, answer distributions and missingness, survey completion and elapsed time, and actionable findings. Use only analyses the design supports. Do not publish or share the raw responses.

```bash
python3 scripts/analyze_export.py assets/squidwards-fictional-export.csv assets/squidwards-analysis-plan.json --out-dir build/squidwards-report
```

**No Colab account is needed.** The assistant can run this command locally when you supply the export and the verified analysis plan, or help build the plan from your questionnaire and the actual response codes. It should ask before assuming what a code or blank means. For the complete fictional walkthrough, including the two comparisons and both map views, run:

```bash
python3 scripts/run_brewery_example.py --out-dir build/brewery-walkthrough
```

The analyzer creates aggregate JSON and Markdown with linked SVG charts. Keep the report and its current chart files together. The skill adds interpretation and limitations. The two main result sections are **What people answered** and **How the survey was taken**. The full worked example adds subgroup comparisons and a fictional Huntington Avenue catchment diagram: 80% are within 15 minutes by design. A separate regional network-origin map demonstrates survey metadata, not travel time. Each analysis leads with the takeaway and suggested next test, then gives charts, counts and methods. It explains why these unrelated items do not support factor analysis. For real surveys, a geographic chart requires approved data, and exported location is approximate network origin, not residence.

## Practice with Squidward’s Brewery

Squidward’s is a fictional taproom in Boston near Northeastern’s campus. The example shows the whole workflow: ask questions, download a Qualtrics-style CSV, then inspect what people answered and how they took the survey.

- [Take the live practice survey](https://neu.co1.qualtrics.com/jfe/form/SV_ai0idZLWYRMhnHo) using invented answers. It has no scheduled close date. These submissions stay separate from the public demo files.
- [Work through the full illustrated report](references/squidwards-brewery-example.md) or [download the PDF](reports/squidwards-brewery-report.pdf). The worked report uses only generated records.
- [Optional: run the notebook in Colab](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/qualtrics-report-template.ipynb), or open the [same notebook](assets/qualtrics-report-template.ipynb) in Jupyter on your machine.

### Run all fictional examples locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-factor-analysis.txt
python scripts/run_all_demos.py --out-dir build/all-squidwards-demos
```

This runs the descriptive report, the factor analysis, the verified comment aggregation, the age/interest comparison, Boston locality analysis, and a paired-night music experiment. The comment module aggregates bundled example annotations; it does not make automatic requests to a model. For your own export, your assistant uses the selected analyses that fit your instrument rather than automatically applying every demo.

## Optional advanced example: factor analysis

The live form adds 12 optional agreement ratings. The [factor-analysis lesson](references/squidwards-factor-analysis.md) uses **600 separately simulated records** on those items, not live submissions. It demonstrates ordinal correlations, parallel analysis, rotated loadings and a holdout check. The initial seven unrelated questions are still a separate descriptive example.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-factor-analysis.txt
python scripts/squidwards_factor_analysis.py --out-dir build/squidwards-factor-analysis
```

[Notebook source](assets/squidwards-factor-analysis.ipynb) · [Optional: Open in Colab](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/squidwards-factor-analysis.ipynb) · [Synthetic rating data](assets/squidwards-efa-synthetic.csv)

## Optional language-model analysis: written feedback

The [comment-analysis lesson](references/squidwards-comment-analysis.md) uses invented comments and an [auditable coding prompt](references/squidwards-comment-coding-prompt.md). The model proposes themes, stance and evidence spans; a reviewer checks them, then local Python aggregates validated labels. The included annotations are a worked example, not a model-accuracy benchmark. For real comments, remove identifying material and use an approved processing environment before providing any text to a model.

```bash
python3 scripts/aggregate_comment_themes.py --out-dir build/squidwards-comments
```

## Optional conditional analysis: who is interested?

The [subgroup analysis lesson](references/squidwards-conditional-analysis.md) uses a separate synthetic dataset with age bands and visit frequency. It compares raw interest with interest at a common visit-frequency mix. This teaches why a single overall bar can conceal a misleading pattern. It does not collect age from the live form.

```bash
python scripts/squidwards_conditional_analysis.py --out-dir build/squidwards-conditional
```

## Optional locality analysis: nearby regulars

The Boston [locality lesson](references/squidwards-locality-analysis.md) uses synthetic travel times to Huntington Avenue and visit frequency. It sets 80% of the teaching sample within 15 minutes, retains unknowns, and checks a stricter 10-minute cutoff. No real addresses, age, or location are collected by the live practice form.

[Paired live-music field test](references/squidwards-live-music-pilot.md): check actual attendance and break-even against the survey recommendation.

## Files and license

- [Skill instructions](SKILL.md), [import guide](references/qualtrics-import.md), and [reporting guide](references/qualtrics-reporting.md)
- [Fictional Advanced TXT](assets/squidwards-qualtrics-import.txt), [fictional response CSV](assets/squidwards-fictional-export.csv), and [source notes](SOURCES.md)
- [Illustrated report](references/squidwards-brewery-example.md) and [downloadable PDF](reports/squidwards-brewery-report.pdf)

The code and original workflow documentation are MIT-licensed. The fictional brand artwork and original figurine reference are for the unofficial tutorial; the code license does not grant rights in third-party characters, brand assets, or marks. This is not affiliated with Qualtrics or Nickelodeon.

## The fictional taproom

![Squidward’s Brewery brand mark](assets/squidwards-brand/brewery-lockup.svg)

![Painted wooden taproom and squid mascot](assets/squidwards-brand/taproom-hero.webp)
