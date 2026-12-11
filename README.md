# Qualtrics

An installable skill that takes you from a survey brief to an importable Qualtrics draft, then from a response export to a reproducible, illustrated report. It does not publish the survey or access your account automatically.

**Try it with no account:** [Open the runnable notebook in Colab](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/qualtrics-report-template.ipynb) and choose **Runtime → Run all**. The Squidward’s Brewery data are already included and entirely fictional. [Full worked report](references/squidwards-brewery-example.md) · [PDF report](reports/squidwards-brewery-report.pdf) · [Notebook source](assets/qualtrics-report-template.ipynb)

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

## 3. Sign in to Northeastern Qualtrics and import

Start at [Northeastern’s Qualtrics portal](https://qualtrics.northeastern.edu/) and choose **Log In to Qualtrics**, or use the [direct Northeastern sign-in](https://neu.co1.qualtrics.com/homepage/ui). Current Northeastern faculty, staff, and students can access it through their university account. See [Northeastern survey access guidance](https://uds.northeastern.edu/survey-research/survey-tools/) and the [institutional Qualtrics policy](https://qualtrics.northeastern.edu/qualtrics-policy/) for account access, sensitive data, and any approvals needed before fielding a survey.

Create a new blank Survey project. In the survey editor, choose **Tools → Import/Export → Import survey** and select the Advanced TXT. Check the [import and preview checklist](references/qualtrics-import.md). In the builder verify skip logic, required answers, exclusive choices, privacy and accessibility; preview on desktop and phone. Publish only after review. The Squidward example is for practice, not collecting actual responses.

## 4. Turn the export into a report

In Qualtrics, open **Data & Analysis → Export & Import → Export Data**. Download a CSV with the confirmed export options and pair it with the survey version and an [analysis plan](assets/squidwards-analysis-plan.json). For checkbox questions, split the choices into columns and verify how skipped groups are represented; do not treat a skipped group as an explicit None. Use a fresh output folder and a machine approved for the sensitivity of your data. Never put real respondent rows or credentials into the public example.

> Analyze this authorized Qualtrics CSV using the attached questionnaire and codebook. Give me a full report with inline charts, exact question wording and denominators, answer distributions and missingness, survey completion and elapsed time, and actionable findings. Use only analyses the design supports. Do not publish or share the raw responses.

```bash
python3 scripts/analyze_export.py assets/squidwards-fictional-export.csv assets/squidwards-analysis-plan.json --out-dir build/squidwards-report
```

The analyzer creates aggregate JSON and Markdown with linked SVG charts. Keep the report and its current chart files together. The skill adds interpretation and limitations. The two main result sections are **What people answered** and **How the survey was taken**. The full worked example adds two defined subgroup comparisons and a fictional network-origin map. It explains why these unrelated items do not support factor analysis. For real surveys, a geographic chart requires approved data, and exported location is approximate network origin, not residence.

## Files and license

- [Skill instructions](SKILL.md), [import guide](references/qualtrics-import.md), and [reporting guide](references/qualtrics-reporting.md)
- [Fictional Advanced TXT](assets/squidwards-qualtrics-import.txt), [fictional response CSV](assets/squidwards-fictional-export.csv), and [source notes](SOURCES.md)
- [Illustrated report](references/squidwards-brewery-example.md) and [downloadable PDF](reports/squidwards-brewery-report.pdf)

The code and original workflow documentation are MIT-licensed. The fictional brand artwork and original figurine reference are for the unofficial tutorial; the code license does not grant rights in third-party characters, brand assets, or marks. This is not affiliated with Qualtrics or Nickelodeon.
