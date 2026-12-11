# Squidward’s Brewery: fictional Boston taproom survey

![Squidward’s Brewery: a painted blue squid badge and navy letterpress wordmark on cream](../assets/squidwards-brand/brewery-lockup.svg)

## Executive summary: attract more business without committing to large costs

**Start with the menu, not an app or a recurring music budget.** Keep the dependable favorites and rotate one seasonal option using existing equipment and staff. In the fictional responses, 51 of 88 (58%) preferred a mix of new and familiar. This is the clearest low-cost idea to test; the survey does not establish that it will increase visits.

| Priority | What to do | Why this is worth testing | What to measure |
| --- | --- | --- | --- |
| 1 · Low commitment | Rotate one drink or alcohol-free option while keeping the core menu. | 51/88 preferred a mix. You can try it without a permanent menu expansion. | Compare transactions, repeat visits, waste, and contribution margin with comparable shifts. |
| 2 · Targeted, capped pilot | Run one small live show on an otherwise slow night and promote it to nearby weekly visitors. | **266/392 (67.9%)** of nearby weekly visitors chose live music first, versus **340/1,408 (24.1%)** of everyone else in the Boston exercise. The overall 33.7% hides the audience most likely to return. | Compare incremental visits and margin with similar no-music nights; subtract artist, overtime and promotion costs. |
| 3 · Small pilot | Try a limited snack offering with low spoilage before changing the kitchen. | 37/88 (42.0%) rated snacks very or extremely important in the separate seven-question example. | Track snack attachment, usable margin and waste. Stop if the waste or prep time outweighs the gain. |
| Defer | Don’t build a recommendation app yet. | 33/88 (37.5%) were very or extremely interested, with no evidence they would use it. | Test a menu card or simple recommendations page first. |

**Who to test it with:** In a separate simulated Boston file, 392 of 1,800 records were from nearby people who visit a brewery weekly. Of that group, 295 (75.3%) reported high repeat-visit intent. Target the one-night show at that segment, then track return visits as well as show-night turnout. Keep the menu rotation as a low-cost test for the wider audience. The segment is a teaching example, not an estimate of local demand.

**Break-even example, not a survey result:** If an event costs $240 and you earn $8 in contribution margin per additional visit, it needs 30 additional visits just to cover that cost. Use actual cash and staff costs in a real pilot. Cost-effectiveness is a decision to test, not something this fictional survey can measure.

Squidward’s is an invented small craft brewery near Northeastern’s Boston campus; there is no real business or street address. This repository uses fictional inputs, not any real brewery’s results. The software works with an authorized survey export and its verified codebook.

![Painted wooden squid figurine beside a miniature blue New England taproom](../assets/squidwards-brand/taproom-hero.webp)

The brewery and its artwork are an unofficial teaching example. [Brand assets and typography](../assets/squidwards-brand/README.md).

**Try the import:** Download [the ready-to-upload TXT](../assets/squidwards-qualtrics-import.txt) and import it into a new, unpublished Qualtrics Survey. Use the [instrument JSON](../assets/squidwards-survey.json) to regenerate it. The TXT doesn’t carry builder settings. Make None exclusive, and check the preview. The downloadable copy is for learning the import process.

## Take the practice survey

[Open the live practice survey](https://neu.co1.qualtrics.com/jfe/form/SV_ai0idZLWYRMhnHo). Answer as an imagined visitor, not as yourself. This form has no scheduled close date. Practice submissions are not added to the synthetic file or the published results.

## Run the analysis

[Download the full PDF report](../reports/squidwards-brewery-report.pdf).

From a local copy of the repo, run:

```bash
python3 scripts/run_brewery_example.py --out-dir build/brewery-walkthrough
```

This runs the fictional CSV through the analyzer and writes the tables, report and charts. [Optional: Open in Colab](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/qualtrics-report-template.ipynb) and choose **Runtime → Run all**, or open the [notebook](../assets/qualtrics-report-template.ipynb) locally in Jupyter. [Fictional CSV](../assets/squidwards-fictional-export.csv) · [Analysis plan](../assets/squidwards-analysis-plan.json).

## Questionnaire

| Item | Exact question | Response format |
| --- | --- | --- |
| `visits` | How often do you visit a craft brewery? | Ordered single choice |
| `experience` | What mix would make you most likely to return? | Single-choice category |
| `music` | Which best describes your interest in live music? | Single-choice category |
| `snacks` | How important are snacks to your taproom visit? | Ordered single-choice rating |
| `ai_interest` | How interested are you in an assistant for local brewery recommendations? | Ordered single-choice rating |
| `barriers` | What made it harder to finish the experience? | Checkboxes; None is exclusive |
| `comment` | What could we improve? | Optional free text; counted, not quoted |

## Data and eligibility

Survey version: `FICTIONAL-1`. All 100 input rows are invented: 88 normal finished records, eight normal unfinished records, and four test records. Only the 88 finished normal records enter question-level analysis. The standard aggregate report suppresses small groups; the test count here describes the intentionally constructed public fixture, not a disclosure exception for real data.

Finished normal/offline records; counts are records, not necessarily unique attendees.

Source SHA-256: `d48661b65a3bcc1fde538988f968ea2187e695656c4bbf02ebf283785e81cf2b`

## What people answered
Percentages use each item's valid denominator. Multi-select percentages can exceed 100% in total.

### visits: How often do you visit a craft brewery?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-1.svg)

- Yearly or less: 20 (22.7%)
- Monthly: 40 (45.5%)
- Weekly or more: 28 (31.8%)

### experience: What mix would make you most likely to return?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-2.svg)

- Mostly familiar: 19 (21.6%)
- A mix of new and familiar: 51 (58.0%)
- Mostly new: 18 (20.5%)

### music: Which best describes your interest in live music?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-3.svg)

- Not interested: 24 (27.3%)
- Interested, have not attended: 40 (45.5%)
- Have attended: 24 (27.3%)

### snacks: How important are snacks to your taproom visit?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-4.svg)

- Not at all: 11 (12.5%)
- Slightly: 21 (23.9%)
- Moderately: 19 (21.6%)
- Very: 27 (30.7%)
- Extremely: 10 (11.4%)

### ai_interest: How interested are you in an assistant for local brewery recommendations?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-5.svg)

- Not at all: 23 (26.1%)
- Slightly: 13 (14.8%)
- Moderately: 19 (21.6%)
- Very: 14 (15.9%)
- Extremely: 19 (21.6%)

### barriers: What made it harder to finish the experience?
Valid responses: 88.

![Percentage of valid item responses by choice; exact counts follow.](../assets/squidwards-charts/item-6.svg)

- Audio or captions: 13 (14.8%)
- Access issue: 8 (9.1%)
- None: 69 (78.4%)

### comment: What could we improve?
Valid responses: 18.
Non-substantive or missing: blank unspecified (70).
Comments counted, not copied or interpreted by the script.

### Interpretation and follow-up
- **Visit frequency:** 68 of 88 (77.3%) said they visit at least monthly. This describes the mix of records, not New England brewery visitors generally.
- **Snacks:** 37 of 88 (42.0%) selected Very or Extremely. Try a limited snack option before adding a full menu.
- **Recommendation assistant:** 33 of 88 (37.5%) selected Very or Extremely interested. Test a prototype with volunteers before treating stated interest as adoption.
- **Barriers and comments:** Audio or captions was checked more often than access (13 vs. 8 of 88). Selections can overlap. Eighteen records included a comment; this example does not quote or code comments.

## Exploratory comparisons

These two comparisons use finished records with valid answers to both questions. The percentages are within visit-frequency groups, not shares of the entire sample. No weighting, significance tests, or causal claims are used.

### Preference for a mix of new and familiar options

![Share by visit-frequency group](../assets/squidwards-charts/mix-by-frequency.svg)

| Visit frequency | Valid n | Selected or top-two | Other valid answers | Share |
| --- | ---: | ---: | ---: | ---: |
| Yearly or less | 20 | 11 | 9 | 55.0% |
| Monthly | 40 | 22 | 18 | 55.0% |
| Weekly or more | 28 | 18 | 10 | 64.3% |

### Snacks rated very or extremely important

![Share by visit-frequency group](../assets/squidwards-charts/snacks-by-frequency.svg)

| Visit frequency | Valid n | Selected or top-two | Other valid answers | Share |
| --- | ---: | ---: | ---: | ---: |
| Yearly or less | 20 | 7 | 13 | 35.0% |
| Monthly | 40 | 17 | 23 | 42.5% |
| Weekly or more | 28 | 13 | 15 | 46.4% |

Weekly-or-more records show higher preference for a mixed menu than the other two groups in this invented sample (18/28, versus 22/40 and 11/20). The denominators are small and the data are fictional; treat the differences as a demonstration, not as evidence for segmentation.

## Advanced demonstration: factor analysis on different data

The seven original items serve different business questions and are not a scale. To demonstrate factor analysis properly, the practice survey now includes [12 agreement items](../assets/squidwards-factor-module.json) about welcome, comfort, and choice. The [separate illustrated factor-analysis lesson](squidwards-factor-analysis.md) uses 600 simulated records on those items, not submissions. It retains three factors using ordinal parallel analysis, inspects rotated loadings, and checks the patterns in a held-out sample. The recovery shows the method on a case with known simulation structure; it does not identify what brings customers in.

Run the [local factor-analysis command](../README.md#optional-advanced-example-factor-analysis), or [open the optional Colab notebook](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/squidwards-factor-analysis.ipynb).

## How the survey was taken

### Coverage and quality
- Eligible finished response records: 88.
- Exclusions: withheld for small counts.
- Response rate not reported: comparable attendance and one response per attendee were not established or a count was withheld.

### Burden
Durations measure elapsed time, not necessarily active time. No responses were excluded based on elapsed time.

![Median elapsed time and the middle half of durations, by completion flag.](../assets/squidwards-charts/elapsed-time.svg)

- Valid durations: 88; missing or invalid: 0.
- Median: 349.0 s; 25th percentile: 214.5 s; 75th percentile: 470.5 s.
- Duration bands: withheld for small counts.

### Completion, progress and distribution
Normal/offline response records, including unfinished records. Finished can include early exits.

![Counts and shares of normal or offline records by Finished flag.](../assets/squidwards-charts/completion.svg)

- Operational fields present: DistributionChannel, Progress, UserLanguage.
- Completion: 88 of 96 normal records were marked Finished (91.7%); eight were unfinished (8.3%). This is not a survey response rate.
- Progress bands are withheld in the standard report because one nonempty band fell below the five-record threshold.
- Channel: anonymous: 96.
- Language: EN: 96.
- Finished: median 349.0 s (P25 214.5 s; P75 470.5 s); timing n=88.
- Unfinished: median 32.0 s (P25 26.75 s; P75 45.25 s); timing n=8.
Rows or categories with inadequate disclosure-safe evidence are omitted. IP geography does not establish device type or residence.


### Approximate network origin

![New England network-origin detail: Massachusetts 42, Connecticut 21, and Rhode Island 15](../assets/fictional-network-origin-new-england.svg)

**Zoom out:** [View the full contiguous U.S. map](../assets/fictional-network-origin.svg). The fictional file has **0 known-state records outside New England**. Gray means no count was released, not necessarily zero; records without a location cannot be plotted.

The map shows broad network regions, not homes, devices, or proof of a respondent’s physical location. Gray means unavailable or withheld, not necessarily zero. [Accessible region table and source](../assets/fictional-network-origin-table.md).

## Conditional analysis: who is interested in the assistant?

The original sample cannot answer by age because it did not collect age. In the [separate subgroup exercise](squidwards-conditional-analysis.md), the youngest adult band appears more interested in the raw totals (35.9% extremely interested vs. 22.6% for the oldest band). After comparing the groups at the same visit-frequency mix, the ordering reverses (25.4% vs. 32.9%). This is a deliberately simulated example of a composition effect, not evidence about real people. Study the outcome directly with a cross-tab or ordinal regression; PCA and factor analysis organize predictors or related items, not the answer to “who.”

## Boston locality: what do nearby visitors want?

The [Boston locality exercise](squidwards-locality-analysis.md) treats an estimated distance of five miles or less as local and keeps unknown distances separate. In the invented dataset, **838 of 1,587 records with a known distance were local (52.8%)**. Local weekly brewery visitors were a sizable group: **392 records**, with **295 of 392 (75.3%)** reporting high repeat-visit intent. **Live music is the useful split:** 67.9% of nearby weekly visitors picked it first, versus 24.1% of everyone else. That contrast is more actionable than 33.7% overall. The lesson also compares menu and access preferences and checks a ten-mile cutoff. This is separate from the New England state map and from the original 100-record survey example. Network origin alone does not identify residence or travel distance.

## Written feedback: what the counts don't tell us

A [separate set of invented comments](squidwards-comment-analysis.md) shows how a language model can tell apart a request, a complaint, and praise. In that exercise, six of 38 nonblank comments requested or raised a concern about menu rotation and seven praised the menu. Listening only for the word “menu” would miss the distinction. Test a small rotation **alongside** familiar options. The lesson shows exact evidence from the invented comments, how to count overlapping themes, and how to check the coding locally. These are not additional responses to the seven-question example.

## Test it in the taproom: live music versus a usual night

The [paired-night pilot](squidwards-live-music-pilot.md) randomly assigns music within each pair of comparable nights and tests the count of nearby weekly visitors against a no-effect null. In the invented results, music brings **4.75 more nearby regulars per night** (one-sided exact p = **0.016**) and **14 more guests overall**. That falls short of the **30** extra guests needed to break even at the toy costs. It is an audience signal, not a reason to book a series.

## What to do next

Start with a rotating-menu pilot that keeps popular staples, then count actual repeat visits rather than relying on stated intent. Try a single live-music event and compare attendance with a comparable night. Improve audio and captions before the next survey, but do not assume this caused unfinished responses. For a real study, record the recruitment denominator, keep each instrument version, and review small-cell disclosure before sharing.

## Design reference

The original painted wooden figurine supplied by Nik Bear Brown inspired the mascot, painted-wood palette, and generated taproom illustration above.

<img src="../assets/squidwards-brand/figurine-reference.png" alt="Original painted wooden squid figurine with a blue head, green shirt, and pink feet" width="360">
