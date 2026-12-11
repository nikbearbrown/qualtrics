# Squidward’s Brewery: fictional New England example

![Squidward’s Brewery: a painted blue squid badge and navy letterpress wordmark on cream](../assets/squidwards-brand/brewery-lockup.svg)

Squidward’s is an invented small craft brewery. This repository uses fictional inputs, not any real brewery’s results. The software works with an authorized survey export and its verified codebook.

![Painted wooden squid figurine beside a miniature blue New England taproom](../assets/squidwards-brand/taproom-hero.webp)

The brewery and its artwork are an unofficial teaching example. [Brand assets and typography](../assets/squidwards-brand/README.md).

**Try the import:** Download [the ready-to-upload TXT](../assets/squidwards-qualtrics-import.txt) and import it into a new, unpublished Qualtrics Survey. Use the [instrument JSON](../assets/squidwards-survey.json) to regenerate it. The TXT doesn’t carry builder settings. Make None exclusive, check the preview, and do not collect actual responses with this demo.

## Run the analysis

[Download the full PDF report](../reports/squidwards-brewery-report.pdf).

[**Open in Google Colab**](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/qualtrics-report-template.ipynb) and choose **Runtime → Run all**. The fictional export and analysis plan are already embedded. The notebook rebuilds the results, tables, and charts; it requires no Qualtrics login. You can also [download the notebook](../assets/qualtrics-report-template.ipynb), [inspect the fictional CSV](../assets/squidwards-fictional-export.csv), or [read the analysis plan](../assets/squidwards-analysis-plan.json).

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

## Findings at a glance

- **Keep favorites and rotate new options.** 51 of 88 (58.0%) preferred a mix. Test a small rotating menu alongside the core options.
- **Pilot one live-music event before expanding.** 40 of 88 (45.5%) were interested but had not attended. Stated interest does not establish future attendance.
- **Check for friction.** 88 of 96 normal records were marked Finished. Their median elapsed time was 349 seconds, versus 32 seconds for the eight unfinished records. This does not explain why they stopped.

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

## Method choice: why no factor analysis?

Factor analysis asks whether multiple measurements share one or more underlying constructs. Visit frequency, a preferred product mix, prior live-music attendance, snack importance, assistant interest, barriers, and comments were asked to answer different questions. Even the two 5-point ratings measure different things. Do not encode all responses as numbers and claim a latent factor, and do not calculate scale reliability across unrelated items. If a future instrument measures one construct using multiple deliberately designed ordinal items and has an adequate sample, plan an exploratory factor analysis using methods suitable for ordinal data, document the factor-retention decision, and validate the structure separately.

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

![Map of fictional network origin: Massachusetts 42, Connecticut 21, Rhode Island 15. Other regions are not shown as zeros.](../assets/fictional-network-origin.svg)

The map shows broad network regions, not homes, devices, or proof of a respondent’s physical location. Gray means unavailable or withheld, not necessarily zero. [Accessible region table and source](../assets/fictional-network-origin-table.md).

## What to do next

Start with a rotating-menu pilot that keeps popular staples, then count actual repeat visits rather than relying on stated intent. Try a single live-music event and compare attendance with a comparable night. Improve audio and captions before the next survey, but do not assume this caused unfinished responses. For a real study, record the recruitment denominator, keep each instrument version, and review small-cell disclosure before sharing.

## Design reference

The original painted wooden figurine supplied by Nik Bear Brown inspired the mascot, painted-wood palette, and generated taproom illustration above.

<img src="../assets/squidwards-brand/figurine-reference.png" alt="Original painted wooden squid figurine with a blue head, green shirt, and pink feet" width="360">
