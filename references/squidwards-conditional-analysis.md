# Squidward's Brewery: Who is extremely interested in the AI assistant?

**Teaching data only.** These 4,800 simulated adult responses are separate from the practice survey and the factor-analysis dataset. Age is not collected for this exercise in the live survey. These are not brewery customers, and the results are not market research.

![Observed and visit-frequency-standardized extreme AI interest by age. The observed comparison favors the youngest group; the adjusted comparison favors the oldest group. Exact values are in the table.](../figures/squidwards-conditional-interest.svg)

## What we asked and what we counted

- **Age band:** 21–29, 30–44, 45–64, or 65+ (synthetic only; no exact ages).
- **Visit frequency:** Less than monthly, monthly, or weekly or more.
- **AI interest:** 1 Not at all interested, 2 Slightly interested, 3 Moderately interested, 4 Very interested, 5 Extremely interested. The main outcome is the share who selected **5**, not the share who selected 4 or 5. The [machine-readable output](../assets/squidwards-conditional-results.json) retains counts for all five responses.

Start by answering two different questions: **Who in this sample said “extremely interested”?** Then **how do the age groups compare if they all have the same mix of visit frequencies?**

| Age | Extremely interested / all in band | Observed share (95% interval) | Adjusted share (95% interval) |
|---|---:|---:|---:|
| 21–29 | 415 / 1,156 | 35.9% (33.2–38.7%) | 25.4% (22.8–28.2%) |
| 30–44 | 397 / 1,368 | 29.0% (26.7–31.5%) | 28.0% (25.8–30.1%) |
| 45–64 | 345 / 1,441 | 23.9% (21.8–26.2%) | 29.0% (26.5–31.4%) |
| 65+ | 189 / 835 | 22.6% (19.9–25.6%) | 32.9% (28.6–37.2%) |

Weekly visitors were more likely to select 5: **728/1,470 (49.5%)**, versus **426/1,707 (25.0%)** for monthly and **192/1,623 (11.8%)** for less than monthly. But **62.5%** of the youngest group were weekly visitors against **9.2%** of the oldest, so their raw age-group percentages mix two differences.

## How to adjust: apply the same visit mix to every age group

Every cell below gives the count who chose 5, the cell denominator, and the resulting percentage. Use the denominator for that cell, not the total sample.

| Age | Less than monthly | Monthly | Weekly or more |
|---|---:|---:|---:|
| 21–29 | 14/140 (10.0%) | 64/294 (21.8%) | 337/722 (46.7%) |
| 30–44 | 41/338 (12.1%) | 136/606 (22.4%) | 220/424 (51.9%) |
| 45–64 | 70/612 (11.4%) | 143/582 (24.6%) | 132/247 (53.4%) |
| 65+ | 67/533 (12.6%) | 83/225 (36.9%) | 39/77 (50.6%) |

Use the overall sample mix as the reference: **33.8% less than monthly, 35.6% monthly, 30.6% weekly or more.** For ages 21–29, multiply each of the three cell rates by its reference weight, then add: `(1623/4800) × (14/140) + (1707/4800) × (64/294) + (1470/4800) × (337/722) = 25.4%`. Do the same for every age band. The adjusted comparison answers a different question from the observed one; it does not replace it.

## What decision is supportable?

The raw comparison alone would point to the youngest visitors. The standardized comparison reverses that ordering. **Don't target an age segment from the raw percentages.** For a real pilot, consider testing across visit-frequency groups and ask people what they would use an assistant for. This result does not show that aging or visiting more causes AI interest, nor that expressed interest predicts adoption. The simulator deliberately made younger respondents more likely to visit weekly, frequent visitors more likely to be extremely interested, and older respondents modestly more likely to be interested at a given visit frequency. Real survey relationships need not follow that design.

**Audit:** The raw intervals are Wilson 95% intervals. Adjusted intervals use 4,000 bootstrap resamples within the age-by-visit cells, treating the reference visit mix as fixed. The smallest cell is 77; its wide observed interval (39.7–61.5%) is a reason not to overread it. The script stops rather than silently estimating if a cell has fewer than 30 observations (a tutorial guardrail, not a universal cutoff). For live data, audit missing responses and selection bias, report the eligible denominator, review or suppress small cells where appropriate, and don't add demographics unless needed for a specified decision. If the full rating distribution matters, show it separately by group or consider an ordinal model with assumption checks rather than treating 1–5 as equally spaced.

## Run locally

From the repository root, with Python 3:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-factor-analysis.txt
python scripts/squidwards_conditional_analysis.py --out-dir build/squidwards-conditional-analysis
python tests/check_conditional_analysis.py
```

The script takes no input, uses seed `774212`, and builds the [synthetic CSV](../assets/squidwards-conditional-synthetic.csv), [summary JSON](../assets/squidwards-conditional-results.json), and SVG from scratch. It does not contact Qualtrics or require Colab.
