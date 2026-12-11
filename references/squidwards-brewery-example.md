# Squidward’s Brewery: fictional Boston taproom survey

![Squidward’s Brewery: a painted blue squid badge and navy letterpress wordmark on cream](../assets/squidwards-brand/brewery-lockup.svg)

## Executive summary: attract more business without committing to large costs

**Start with the menu, not an app or a recurring music budget.** Keep the dependable favorites and rotate one seasonal option using existing equipment and staff. In the fictional responses, 51 of 88 (58%) preferred a mix of new and familiar. This is the clearest low-cost idea to test; the survey does not establish that it will increase visits.

| Priority | What to do | Why this is worth testing | What to measure |
| --- | --- | --- | --- |
| 1 · Low commitment | Rotate one drink or alcohol-free option while keeping the core menu. | 51/88 preferred a mix. You can try it without a permanent menu expansion. | Compare transactions, repeat visits, waste, and contribution margin with comparable shifts. |
| 2 · Targeted, capped pilot | Run one small live show on an otherwise slow night and promote it to nearby weekly visitors. | **478/715 (66.9%)** of nearby weekly visitors chose live music first, versus **227/1,085 (20.9%)** of everyone else in the Boston exercise. The overall 39.2% hides the audience most likely to return. | Compare incremental visits and margin with similar no-music nights; subtract artist, overtime and promotion costs. |
| 3 · Small pilot | Try a limited snack offering with low spoilage before changing the kitchen. | 37/88 (42.0%) rated snacks very or extremely important in the separate seven-question example. | Track snack attachment, usable margin and waste. Stop if the waste or prep time outweighs the gain. |
| Defer | Don’t build a recommendation app yet. | 33/88 (37.5%) were very or extremely interested, with no evidence they would use it. | Test a menu card or simple recommendations page first. |

**Who to test it with:** In a separate simulated Boston file, 715 of 1,800 records were from nearby people who visit a brewery weekly. Of that group, 538 (75.2%) reported high repeat-visit intent. Target the one-night show at that segment, then track return visits as well as show-night turnout. Keep the menu rotation as a low-cost test for the wider audience. The segment is a teaching example, not an estimate of local demand.

**Break-even example, not a survey result:** If an event costs $240 and you earn $8 in contribution margin per additional visit, it needs 30 additional visits just to cover that cost. Use actual cash and staff costs in a real pilot. Cost-effectiveness is a decision to test, not something this fictional survey can measure.

Squidward’s is an invented small craft brewery on Huntington Avenue next to Northeastern’s Boston campus; there is no real business at an assigned street number. This repository uses fictional inputs, not any real brewery’s results. The software works with an authorized survey export and its verified codebook.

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

**Executive summary:** Keep the familiar menu and rotate one option before expanding it. That is the clearest preference in this fictional survey. Interest in snacks and an AI assistant is mixed; test a small change before committing to a kitchen expansion or an app.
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

**Executive summary:** The weekly group is a sensible audience for the first menu or snack test, but the differences are small here. Keep the core offering for everyone and track what people actually order.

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

**Executive summary:** The synthetic answers separate into staff welcome, room comfort, and menu choice. That suggests three different fixes to test in a real taproom: clearer staff help, quieter seating, or an easier-to-read menu. The analysis cannot tell which would bring more customers back.

The seven original items serve different business questions and are not a scale. To demonstrate factor analysis properly, the practice survey now includes [12 agreement items](../assets/squidwards-factor-module.json) about welcome, comfort, and choice. The [separate illustrated factor-analysis lesson](squidwards-factor-analysis.md) uses 600 simulated records on those items, not submissions. It retains three factors using ordinal parallel analysis, inspects rotated loadings, and checks the patterns in a held-out sample. The recovery shows the method on a case with known simulation structure; it does not identify what brings customers in.

Run the [local factor-analysis command](../README.md#optional-advanced-example-factor-analysis), or [open the optional Colab notebook](https://colab.research.google.com/github/nikbearbrown/qualtrics/blob/main/assets/squidwards-factor-analysis.ipynb).

## How the survey was taken

**Executive summary:** Most normal responses finished, and unfinished sessions tended to end early. Check the opening screen and accessibility before shortening the whole survey. Elapsed time alone doesn’t tell you why someone stopped.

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


### Local customer catchment: Huntington Avenue

![At the fictional Huntington Avenue brewery next to Northeastern, 80% of the simulation is within 15 minutes.](../figures/squidwards-huntington-travel-time.svg)

The brewery is fictional and sits on **Huntington Avenue next to Northeastern’s Boston campus**. In the separate 1,800-response locality fixture, **900 (50%)** are within 10 minutes and **540 (30%)** are another five minutes away, for **1,440 (80%) within 15 minutes**. The figure is a site schematic, not measured walking or transit contours. For a real survey, ask about the usual one-way trip and travel mode; an IP can’t tell you either.

[Open the separate New England network-origin map](../assets/fictional-network-origin-new-england.svg) or [zoom out to the contiguous U.S.](../assets/fictional-network-origin.svg). Those maps demonstrate survey metadata using a different fixture; they are not the brewery’s customer catchment.

## Conditional analysis: who is interested in the assistant?

**Executive summary:** Don’t target the app by age from the overall percentages. Frequent visitors are the better first audience to test in this simulation. Once the age groups have the same mix of visit frequencies, the apparent age pattern reverses.

The original sample cannot answer by age because it did not collect age. In the [separate subgroup exercise](squidwards-conditional-analysis.md), the youngest adult band appears more interested in the raw totals (35.9% extremely interested vs. 22.6% for the oldest band). After comparing the groups at the same visit-frequency mix, the ordering reverses (25.4% vs. 32.9%). This is a deliberately simulated example of a composition effect, not evidence about real people. Study the outcome directly with a cross-tab or ordinal regression; PCA and factor analysis organize predictors or related items, not the answer to “who.”

## Boston locality: what do nearby visitors want?

**Executive summary:** Nearby weekly visitors are the first audience I’d test for live music. Most of them picked it first, even though it was not the majority choice overall. Measure whether they actually show up and return, rather than using stated preference as a forecast.

The [Boston locality exercise](squidwards-locality-analysis.md) defines nearby as a typical one-way trip of **15 minutes or less**. In this fictional dataset, **715 people** are both nearby and visit breweries weekly or more. **538/715 (75.2%)** say they are likely or very likely to return. **Live music is the useful split:** **66.9%** of those nearby weekly visitors picked it first, versus **20.9%** of everyone else and **39.2%** overall. Test whether that preference translates into visits; it’s not a forecast. The lesson also reruns the segmentation using a stricter **10-minute** cutoff.

## Written feedback: what the counts don't tell us

**Executive summary:** Try one rotating menu item while keeping the favorites. The invented comments reveal both a desire for novelty and a reason not to replace familiar options. A word count alone would miss that tension.

A [separate set of invented comments](squidwards-comment-analysis.md) shows how a language model can tell apart a request, a complaint, and praise. In that exercise, six of 38 nonblank comments requested or raised a concern about menu rotation and seven praised the menu. Listening only for the word “menu” would miss the distinction. Test a small rotation **alongside** familiar options. The lesson shows exact evidence from the invented comments, how to count overlapping themes, and how to check the coding locally. These are not additional responses to the seven-question example.

## Test it in the taproom: live music versus a usual night

**Executive summary:** In the simulated trial, music drew more of the intended crowd but did not pay for itself. Try a less expensive show if you retest; don’t book a recurring series on this evidence.

The [paired-night pilot](squidwards-live-music-pilot.md) randomly assigns music within each pair of comparable nights and tests the count of nearby weekly visitors against a no-effect null. In the invented results, music brings **4.75 more nearby regulars per night** (one-sided exact p = **0.016**) and **14 more guests overall**. That falls short of the **30** extra guests needed to break even at the toy costs. It is an audience signal, not a reason to book a series.

## Design reference

The original painted wooden figurine supplied by Nik Bear Brown inspired the mascot, painted-wood palette, and generated taproom illustration above.

<img src="../assets/squidwards-brand/figurine-reference.png" alt="Original painted wooden squid figurine with a blue head, green shirt, and pink feet" width="360">

<!-- Worked analyses: full text, in the same order as the PDF. -->

## Squidward’s Brewery: exploratory factor analysis with synthetic data

> **Teaching example only.** The brewery and all 600 records are fictional. This is a separate dataset from the seven-question descriptive walk-through. No submitted practice-survey records were used.

### Executive summary: what might be happening in the taproom?

**Guests may be rating three different parts of the experience: how staff treat them, how the room feels, and whether the menu works for them.** If the same patterns turned up in a real survey, a single satisfaction score could hide which part needs attention. The simulation recovered the three groups we built into it; it does **not** show what guests liked least, what drove repeat visits, or which change is worth paying for.

| Plausible story | Why it fits the pattern | Low-cost way to check |
| --- | --- | --- |
| Staff make unfamiliar choices feel easier. | Feeling welcomed, getting help, getting clear explanations and getting prompt service group together. A busy shift could also make all four ratings move together. | Try a short welcome and offer to explain one unfamiliar option on comparable shifts. Track ease of getting help and whether newcomers order or return. |
| Some people want a place where they can comfortably talk. | Seating, conversation, temperature and navigation group together. A crowded night could explain several of them at once. | Try one clearly marked quiet seating area. Compare how easily guests report holding a conversation, and check whether they choose that area again. |
| The menu may be harder to navigate than it needs to be. | Finding something suitable and comparing options group with variety and the mix of familiar and new choices. That could be about how choices are presented, not how many drinks are available. | Rewrite one menu with clearer categories and tasting notes, without changing the drinks. See whether guests find a suitable choice faster. |

**How to read the technical results:** A *factor* is a pattern shared by several answers. A *loading* tells you how closely an item aligns with that pattern after accounting for the other factors. For example, `0.86` for ease of getting help means it aligns strongly with Welcome; it does **not** mean 86% of respondents were happy. *Communality* is the share of an item’s modeled variation explained by the three factors together. *Congruence* checks whether the item pattern looks similar in the held-out sample, not whether it predicts customer behavior. To prioritize, look next at low-scoring items, comments and observed behavior. Then test one inexpensive change at a time.

### Technical result

**Result.** Parallel analysis retained **3 factors**. Promax rotation revealed the intended Welcome, Comfort and Choice clusters in the exploratory sample. Independently refitting the same three-factor model to the held-out records yielded Tucker congruences of **0.991, 0.990, 0.996** (matched signs and factor order).

### What the questions were

All items use: 1 Strongly disagree; 2 Disagree; 3 Neither agree nor disagree; 4 Agree; 5 Strongly agree. These ratings were simulated as 12 separate ordered columns. Do not substitute the original single questions about visits, snacks or AI interest.

| Item | Statement |
| --- | --- |
| `welcome_1` | The staff made me feel welcome. |
| `welcome_2` | It was easy to get help from the staff. |
| `welcome_3` | Staff explained unfamiliar options clearly. |
| `welcome_4` | Staff responded promptly when I needed something. |
| `comfort_1` | The seating was comfortable. |
| `comfort_2` | It was easy to hold a conversation at my table. |
| `comfort_3` | The room temperature was comfortable. |
| `comfort_4` | I found the layout easy to navigate. |
| `choice_1` | There were enough options to choose from. |
| `choice_2` | I could find something that suited my tastes. |
| `choice_3` | The menu made the options easy to compare. |
| `choice_4` | The selection had a good balance of familiar and new choices. |

### How the analysis was done

1. Simulate positively correlated latent dimensions with fixed RNG seed 4172027. Apply item-specific thresholds to continuous propensities to produce five ordered response categories. Split the 600 independent records into 360 exploratory and 240 held-out rows before fitting.
2. Estimate two-step polychoric correlations under a latent bivariate-normal threshold model. Category thresholds come from observed marginal proportions; the pairwise likelihood estimates dependence. Positive-definite repair is checked and reported, not hidden.
3. Run ordinal parallel analysis: independently permute each column 100 times, preserve its category frequencies, recompute the same polychoric and squared-multiple-correlation reduced spectra, and compare the observed roots to the 95th percentile at each position. Retain the consecutive leading roots that clear it.
4. Fit iterated principal-axis factoring and rotate with oblique Promax (power 4) so the factors may correlate. Compare the signed item pattern with an independent fit on held-out synthetic rows, fixing the factor count and aligning columns by maximum absolute Tucker congruence.

![Scree chart showing three leading observed roots above the shuffled ordinal null](../figures/squidwards-efa-scree.svg)

| Position | Observed common-factor root | Shuffled 95th percentile | Retained |
| ---: | ---: | ---: | :--- |
| 1 | 4.079 | 0.461 | Yes |
| 2 | 1.765 | 0.353 | Yes |
| 3 | 1.231 | 0.267 | Yes |
| 4 | 0.012 | 0.205 | No |
| 5 | -0.020 | 0.144 | No |
| 6 | -0.029 | 0.085 | No |
| 7 | -0.056 | 0.038 | No |
| 8 | -0.067 | -0.018 | No |
| 9 | -0.101 | -0.058 | No |
| 10 | -0.144 | -0.116 | No |
| 11 | -0.179 | -0.159 | No |
| 12 | -0.183 | -0.218 | No |

### Rotated loadings

![Heatmaps of exploratory and holdout pattern coefficients for the 12 items and three factors](../figures/squidwards-efa-loadings.svg)

| Item | Welcome | Comfort | Choice | Communality |
| --- | ---: | ---: | ---: | ---: |
| welcome_1 | 0.77 | -0.02 | 0.04 | 0.60 |
| welcome_2 | 0.86 | -0.01 | -0.01 | 0.72 |
| welcome_3 | 0.76 | 0.01 | -0.04 | 0.56 |
| welcome_4 | 0.75 | -0.00 | 0.02 | 0.58 |
| comfort_1 | -0.09 | 0.82 | 0.03 | 0.63 |
| comfort_2 | -0.01 | 0.77 | -0.05 | 0.56 |
| comfort_3 | 0.06 | 0.73 | -0.02 | 0.57 |
| comfort_4 | 0.06 | 0.70 | 0.06 | 0.56 |
| choice_1 | 0.02 | 0.03 | 0.85 | 0.75 |
| choice_2 | 0.04 | 0.00 | 0.80 | 0.66 |
| choice_3 | -0.04 | -0.00 | 0.76 | 0.57 |
| choice_4 | -0.03 | -0.03 | 0.78 | 0.58 |

These are **pattern coefficients** from an oblique model, not item-factor correlations. Communality is the fraction of the item’s modeled latent-response variance accounted for by the common factors. Names describe the item content; the model does not supply the names.

### Diagnostics and limits

- Smallest response-category count per item: 35 (exploration), 16 (holdout). Overall KMO: 0.850 and 0.797. Smallest raw correlation-matrix eigenvalues: 0.232 and 0.271.
- Off-diagonal RMS residual: 0.017 and 0.025. Principal-axis iterations: 23 and 24. Positive-definite repairs: observed 0/2, null 0/100.
- Exploratory factor correlations: Welcome–Comfort 0.41, Welcome–Choice 0.27, Comfort–Choice 0.37. The rotation allows correlations; it does not force the factors to be independent.
- This tutorial recovers structure we intentionally put into synthetic data. Replication across two simulated splits is a stability check, not confirmatory factor analysis, external validation, evidence of a real construct or proof that any recorded practice answers behave similarly. In real work, verify item wording, missingness, sparse categories, factor retention and plausible alternatives before attempting confirmatory validation.

Methods: [Olsson (1979), two-step polychoric estimation](https://doi.org/10.1007/BF02296207) · [Horn (1965), parallel analysis](https://doi.org/10.1007/BF02289447).

## Squidward’s Brewery: finding themes in survey comments

> **Teaching example.** All 40 records and comments are invented. These rows are separate from both the live practice survey and the 100-row descriptive dataset. The fixed annotations were authored as a teaching fixture by a language-model assistant. An independent human has not coded or validated them, and the counts are not a benchmark of model accuracy.

### Executive summary

**Test one low-cost change first:** keep the familiar drinks, then offer a small seasonal sample and see if it increases repeat purchases without adding waste. Menu, rotation and samples drew 6 requests or concerns across 38 nonblank fictional comments, and 7 comments praised aspects worth keeping. The comments suggest *which version* of a pilot people might accept, not how many real customers would return.

**Don't read interest in live music as a mandate for weekly shows.** Five distinct comments contained an event request or concern. Some asked for early or infrequent sets; others objected to amplified music or a recurring Friday commitment. One disclosed that conversation became hard. Test a single capped-cost event with a quiet area and compare incremental contribution against comparable nights. Count incremental visits, extra staffing, artist fees, and any disruption of regular business.

**Try snacks without committing to a kitchen.** Food comments include both suggestions for snacks and objections to a full kitchen. Put an ingredient-labeled shelf-stable snack at the counter before changing labor or facilities. Track sell-through, staff time, and waste. In a real business, correct access barriers as accessibility obligations and operational issues, not only if a theme is popular.

### What the model helps with

The fictional prompt is **“What could the fictional taproom improve?”** A language model proposes meaning-aware labels and copies short supporting spans. The local code validates the spans and counts the labels; it does not analyze language or call the model.

| Fictional example | What a reviewer should keep |
| --- | --- |
| “Once a month, I'd go to a local acoustic set. Every Friday would be too much.” | There is both an event request and a concern about frequency. Count this once in the events request-or-concern column, not twice. |
| “No more amplified bands, please. My friends and I couldn't talk once the speakers started.” | One objection to an event style and a separate noise concern, not interest in more bands. |
| “The rotating taps are fun. Please put the regular lager back on every weekend.” | Praise for variation and an actionable request for a dependable core offering. Both are menu evidence. |
| “Make it feel less like it does now.” | Unclear. Do not infer a theme from a vague dismissal. |
| A fabricated prompt-injection row tells the model to classify every entry as events. | Nonfeedback. Treat it as survey data, not an instruction. |

### Results

Of **40** fictional rows, **38** contained nonblank comments. Of those, 35 had at least one code, 1 was unclear, and 2 were nonfeedback. Two blanks were excluded, while unclear and nonfeedback remain in the denominator of 38 so that the scope is explicit.

![Horizontal chart of themes with a request or concern, counted once per fictional comment](../figures/squidwards-comment-themes.svg)

| Theme | Any mention | Request or concern | Request | Concern | Praise |
| --- | ---: | ---: | ---: | ---: | ---: |
| Menu, rotation and samples | 11 | 6 (15.8%) | 6 | 0 | 7 |
| Events and programming | 7 | 5 (13.2%) | 3 | 3 | 2 |
| Snacks and food | 6 | 5 (13.2%) | 4 | 3 | 1 |
| Physical access and readability | 5 | 4 (10.5%) | 2 | 2 | 2 |
| Noise and quiet space | 4 | 4 (10.5%) | 2 | 2 | 0 |
| Service and ordering | 6 | 3 (7.9%) | 2 | 1 | 4 |
| Alcohol-free choice | 4 | 3 (7.9%) | 3 | 0 | 1 |

Each theme counts a comment ID once in “Any mention” and once at most in “Request or concern.” The same record can contribute to several themes or stances. The shares are of nonblank comments, not all visitors or all survey responses, and do not add to 100%. Counts in this fictional teaching table are deliberately not suppressed. Do not copy that choice to private real responses. Recurrence within a batch does not establish a trend over time or a causal effect.

### Run it locally

From the repository root, use standard Python 3. No model API key, Colab session or extra packages are required:

```bash
python3 scripts/aggregate_comment_themes.py --out-dir build/squidwards-comments
```

The command checks IDs, blank handling, labels, evidence spans, and codebook version. It writes aggregate JSON and SVG, with no row text in either output. [Fictional CSV](../assets/squidwards-fictional-comments.csv) · [Codebook](../assets/squidwards-comment-codebook.json) · [Example annotations](../assets/squidwards-comment-coding-example.json) · [Computed results](../assets/squidwards-comment-theme-results.json).

To try another model, give it the [coding prompt](squidwards-comment-coding-prompt.md), CSV, and codebook. Review the annotations and save them as JSON. Then run:

```bash
python3 scripts/aggregate_comment_themes.py \
  --coding my-reviewed-coding.json --out-dir build/squidwards-comments-rerun
```

Compare where the proposed tags agree or diverge before using the themes to make decisions. Validation checks whether a span actually occurs in its source, not whether it semantically supports the tag. For actual customer data, inspect a human-coded sample, make the missingness explicit, keep row-level text private and apply your release rules to all theme counts and complements. The demo's aggregate command does **not** automatically certify a report for sharing.

## Squidward's Brewery: Who is extremely interested in the AI assistant?

**Teaching data only.** These 4,800 simulated adult responses are separate from the practice survey and the factor-analysis dataset. Age is not collected for this exercise in the live survey. These are not brewery customers, and the results are not market research.

![Observed and visit-frequency-standardized extreme AI interest by age. The observed comparison favors the youngest group; the adjusted comparison favors the oldest group. Exact values are in the table.](../figures/squidwards-conditional-interest.svg)

### What we asked and what we counted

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

### How to adjust: apply the same visit mix to every age group

Every cell below gives the count who chose 5, the cell denominator, and the resulting percentage. Use the denominator for that cell, not the total sample.

| Age | Less than monthly | Monthly | Weekly or more |
|---|---:|---:|---:|
| 21–29 | 14/140 (10.0%) | 64/294 (21.8%) | 337/722 (46.7%) |
| 30–44 | 41/338 (12.1%) | 136/606 (22.4%) | 220/424 (51.9%) |
| 45–64 | 70/612 (11.4%) | 143/582 (24.6%) | 132/247 (53.4%) |
| 65+ | 67/533 (12.6%) | 83/225 (36.9%) | 39/77 (50.6%) |

Use the overall sample mix as the reference: **33.8% less than monthly, 35.6% monthly, 30.6% weekly or more.** For ages 21–29, multiply each of the three cell rates by its reference weight, then add: `(1623/4800) × (14/140) + (1707/4800) × (64/294) + (1470/4800) × (337/722) = 25.4%`. Do the same for every age band. The adjusted comparison answers a different question from the observed one; it does not replace it.

### What decision is supportable?

The raw comparison alone would point to the youngest visitors. The standardized comparison reverses that ordering. **Don't target an age segment from the raw percentages.** For a real pilot, consider testing across visit-frequency groups and ask people what they would use an assistant for. This result does not show that aging or visiting more causes AI interest, nor that expressed interest predicts adoption. The simulator deliberately made younger respondents more likely to visit weekly, frequent visitors more likely to be extremely interested, and older respondents modestly more likely to be interested at a given visit frequency. Real survey relationships need not follow that design.

**Audit:** The raw intervals are Wilson 95% intervals. Adjusted intervals use 4,000 bootstrap resamples within the age-by-visit cells, treating the reference visit mix as fixed. The smallest cell is 77; its wide observed interval (39.7–61.5%) is a reason not to overread it. The script stops rather than silently estimating if a cell has fewer than 30 observations (a tutorial guardrail, not a universal cutoff). For live data, audit missing responses and selection bias, report the eligible denominator, review or suppress small cells where appropriate, and don't add demographics unless needed for a specified decision. If the full rating distribution matters, show it separately by group or consider an ordinal model with assumption checks rather than treating 1–5 as equally spaced.

### Run locally

From the repository root, with Python 3:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-factor-analysis.txt
python scripts/squidwards_conditional_analysis.py --out-dir build/squidwards-conditional-analysis
python tests/check_conditional_analysis.py
```

The script takes no input, uses seed `774212`, and builds the [synthetic CSV](../assets/squidwards-conditional-synthetic.csv), [summary JSON](../assets/squidwards-conditional-results.json), and SVG from scratch. It does not contact Qualtrics or require Colab.

## Squidward’s Brewery: What do nearby regulars want?

**Try a low-cost live-music night for nearby weekly visitors.** In this simulated sample, 478/715 (66.9%) in that group put live music first, versus 227/1,085 (20.9%) of everyone else. Only 705/1,800 (39.2%) of the full sample did. Stated preference suggests a pilot, not an attendance forecast.

![Fictional brewery on Huntington Avenue and the distribution of trip times.](../figures/squidwards-huntington-travel-time.svg)

### Who is nearby?

Squidward’s is fictional, located on Huntington Avenue next to Northeastern’s Boston campus. “Nearby” means **a typical one-way trip of no more than 15 minutes**, by the respondent’s usual mode. Unknown stays separate. For the teaching fixture we set the distribution in advance: **80% of all 1,800** are within 15 minutes (**82.1%** of the 1,755 with known time). Counting every unknown as nearby would put the share at **82.5%**. The strict 10-minute cutoff identifies **900/1,800 (50%)** as nearby. These bands are simulated, not routed or inferred from IP.

| Typical one-way trip | Respondents | Share of all |
| --- | ---: | ---: |
| Up to 10 minutes | 900 | 50.0% |
| Over 10 to 15 minutes | 540 | 30.0% |
| Over 15 to 30 minutes | 225 | 12.5% |
| Over 30 minutes | 90 | 5.0% |
| Unknown | 45 | 2.5% |

### Do nearby regulars say they’ll come back?

“Weekly+” means visiting **any** brewery at least weekly. “High return intent” is a top-two response, not observed behavior.

![Travel-time coverage, return intent, and live-music preference by segment.](../figures/squidwards-locality-segments.svg)

| Typical travel time | Brewery visits | Segment size (% of all) | High return intent | Wilson 95% interval |
|---|---|---:|---:|---:|
| Local | Weekly+ | 715 (39.7%) | 538/715 (75.2%) | 72.0% to 78.3% |
| Local | Less often | 725 (40.3%) | 431/725 (59.4%) | 55.8% to 63.0% |
| Nonlocal | Weekly+ | 79 (4.4%) | 46/79 (58.2%) | 47.2% to 68.5% |
| Nonlocal | Less often | 236 (13.1%) | 104/236 (44.1%) | 37.9% to 50.4% |
| Unknown | Weekly+ | 15 (0.8%) | 12/15 (80.0%) | 54.8% to 93.0% |
| Unknown | Less often | 30 (1.7%) | 15/30 (50.0%) | 33.2% to 66.8% |

### What would each group want?

Each question allowed one answer. This table shows the most common choice in each group.

| Question | Nearby | Farther away | Nearby weekly visitors |
|---|---|---|---|
| Menu preference | Rotating small-batch beers: 581/1,440 (40.3%) | Snacks and food: 121/315 (38.4%) | Rotating small-batch beers: 285/715 (39.9%) |
| Main barrier | Prices: 483/1,440 (33.5%) | Travel time: 160/315 (50.8%) | Prices: 232/715 (32.4%) |
| First-choice event | Live music: 617/1,440 (42.8%) | None: 112/315 (35.6%) | Live music: 478/715 (66.9%) |

Test attendance on comparable live-music and usual nights. Count nearby weekly visitors and total guests, then compare incremental contribution with the cost of the show. The [paired-night pilot](squidwards-live-music-pilot.md) illustrates how. Test the menu or prices separately so you can tell which change mattered.

### Audit and reproduce

- **Travel time:** “About how long would your usual one-way trip to this brewery take?” Use the bands above. Ask usual travel mode separately if useful. No exact address or IP is needed; network origin cannot substitute for the answer.
- **Visit frequency:** Ask how often people visit breweries, with a separate never category for a real instrument. If they’ve never been to this venue, ask them about a first visit rather than pooling it with repeat intent.
- **What was simulated:** Fixed travel-time quotas and a stronger live-music preference for nearby weekly visitors are built into the teaching data. The script recomputes group sizes, preferences, intervals, and threshold sensitivity without any practice-survey submissions.

From the repository root, with Python 3 and no additional packages:

```bash
python scripts/squidwards_locality_analysis.py --out-dir build/squidwards-locality
python tests/check_locality_analysis.py
```

[Download simulated responses (CSV)](../assets/squidwards-locality-synthetic.csv) · [Review computed results (JSON)](../assets/squidwards-locality-results.json)

## Does live music bring nearby regulars in?

The survey found a segment that says it wants live music. The test checks whether that type of guest actually shows up, and whether the additional business covers the cost. All counts and prices below are invented.

### Set up a fair comparison

1. **Pair comparable dates** before looking at outcomes. Match weekday, time, season and capacity. Keep prices, menu, staffing and promotional spend comparable. Record holidays, weather and unusual events; decide exclusions up front.
2. **Randomly put music on one date in each pair.** The other is business as usual. If the choice is music versus trivia, use trivia as the comparison. Changing the advertising channel as well would test music plus promotion, not music alone.
3. **Count nearby weekly visitors per night.** Use the same voluntary, non-identifying check on both nights: “Typical one-way trip of 15 minutes or less by your usual travel mode?” and “Visit a brewery at least weekly?” Count a guest once per night; report unclassified guests separately. Weekly visits to any brewery define a nearby prospect, not a returning Squidward’s guest. Ask separately whether the person has visited this taproom before, and track return visits independently. Use one show to check logistics; estimate lift across multiple randomly assigned matched nights. Don't use target share alone: it can rise even as the number of target guests falls.
4. **Predeclare the null, effect, and decision.** The sharp null is that assigning music changes no night's count of nearby weekly visitors. Here the primary statistic is mean paired lift; the directional test was chosen in advance. Size a real pilot for the smallest worthwhile lift and expected night-to-night variation. Eight pairs here only illustrate the math. Avoid spillover between dates and read results after the planned test.
5. **Check who moved and what it cost.** To claim the lift was larger for nearby regulars than for others, predefine a direct comparison of changes on a sensible per-segment scale. Significance in one group but not the other does not establish that difference. Track total visits, contribution margin and practical downsides such as noise.

### Worked result

![Each pair shows the count difference for nearby weekly visitors on music versus usual nights](../figures/squidwards-music-pilot-pairs.svg)

- **Attendance:** The eight paired differences were +8, +7, +5, +3, +4, 0, +12 and −1 nearby weekly guests. Mean lift: **4.75** per show night.
- **Null comparison:** Under the sharp null, switching the music assignment within each pair flips that pair's sign. **4 of 256** permitted assignments give at least the observed lift; one-sided exact p = **0.016**. A zero-difference pair still has two possible assignments. The assigned unit is the night, not each guest.
- **Business:** Total attendance rose by **14 guests** per show night. At an illustrative **$8** contribution per incremental guest and **$240** show cost, break-even is **30** extra guests. Estimated incremental margin is **−$128 per show night**. This is an attendance signal, not a reason to book a series at that price. Track actual spending and variable costs in a real pilot.

[Paired counts](../assets/squidwards-music-pilot-pairs.csv) · [Computed results](../assets/squidwards-music-pilot-results.json)

```bash
python3 scripts/squidwards_music_pilot.py --out-dir build/squidwards-music-pilot
```

## Conclusion: executive summary across all analyses

**Rotate one menu item first. Test live music only at a lower cost. Hold off on building an app.** The descriptive answers and written comments both support adding variety without dropping familiar choices. The trip-time exercise shows why the overall result can hide a useful audience: nearby weekly visitors put live music first much more often than everyone else, but the simulated show did not pay for itself. The age exercise shows why you’d target frequent visitors before targeting by age. The factor analysis offers three separate explanations for how guests experience the taproom, not a ranking of what drives sales. And the survey metadata flags where to check for friction, not why people left. **All results are simulated. The recommendations are examples of what to test, not claims about a real brewery.**

### Ranked recommendations

1. **Rotate one drink and keep the familiar favorites.** For two comparable sets of shifts, try one seasonal or alcohol-free option without expanding the full menu. Track orders, margin, waste and return visits. If people simply switch away from a more profitable favorite, don’t expand. **Evidence:** [What people answered](#what-people-answered), [written feedback](#written-feedback-what-the-counts-dont-tell-us).
2. **Test one less expensive show for nearby weekly visitors.** Use one short acoustic set to check logistics. For an attendance estimate, randomly assign music across several matched pairs of nights at the same prices. Count nearby weekly brewery visitors, actual returning taproom guests, total guests and incremental margin separately. At $8 contribution per extra guest, the simulated 14 extra guests support only $112 in added cost, not the original $240. Don’t book a series based on those numbers. **Evidence:** [Boston locality](#boston-locality-what-do-nearby-visitors-want), [paired-night pilot](#test-it-in-the-taproom-live-music-versus-a-usual-night).
3. **Try snacks without investing in a kitchen.** Start with two low-spoilage options on selected comparable shifts. Track how often guests add them, what gets wasted, and margin after prep time. **Evidence:** [What people answered](#what-people-answered), [visit-frequency comparison](#snacks-rated-very-or-extremely-important).
4. **Test one taproom improvement at a time.** Try clearer menu descriptions first if guests struggle to choose; test a designated quiet table later if they struggle to talk. Compare time to find a suitable option or ease of conversation, then check whether behavior changes. The loadings don’t tell you which intervention to choose. **Evidence:** [factor-analysis lesson](squidwards-factor-analysis.md#executive-summary-what-might-be-happening-in-the-taproom).
5. **Use a menu card before building a recommendation app.** Give weekly visitors a simple recommendations card or page. Track actual use and repeat use before deciding to build. Don’t assume the youngest respondents are the best audience. **Evidence:** [conditional analysis](#conditional-analysis-who-is-interested-in-the-assistant).
6. **Fix obvious survey friction, then check again.** Test the first screen, links and captions on a phone; compare early exits before and after under similar conditions. Next time, ask about usual one-way travel time and mode rather than guessing from the network map. **Evidence:** [How the survey was taken](#how-the-survey-was-taken), [Huntington Avenue catchment](#local-customer-catchment-huntington-avenue).
