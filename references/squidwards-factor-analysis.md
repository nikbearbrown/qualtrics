# Squidward’s Brewery: exploratory factor analysis with synthetic data

> **Teaching example only.** The brewery and all 600 records are fictional. This is a separate dataset from the seven-question descriptive walk-through. No submitted practice-survey records were used.

## Executive summary: what might be happening in the taproom?

**Guests may be rating three different parts of the experience: how staff treat them, how the room feels, and whether the menu works for them.** If the same patterns turned up in a real survey, a single satisfaction score could hide which part needs attention. The simulation recovered the three groups we built into it; it does **not** show what guests liked least, what drove repeat visits, or which change is worth paying for.

| Plausible story | Why it fits the pattern | Low-cost way to check |
| --- | --- | --- |
| Staff make unfamiliar choices feel easier. | Feeling welcomed, getting help, getting clear explanations and getting prompt service group together. A busy shift could also make all four ratings move together. | Try a short welcome and offer to explain one unfamiliar option on comparable shifts. Track ease of getting help and whether newcomers order or return. |
| Some people want a place where they can comfortably talk. | Seating, conversation, temperature and navigation group together. A crowded night could explain several of them at once. | Try one clearly marked quiet seating area. Compare how easily guests report holding a conversation, and check whether they choose that area again. |
| The menu may be harder to navigate than it needs to be. | Finding something suitable and comparing options group with variety and the mix of familiar and new choices. That could be about how choices are presented, not how many drinks are available. | Rewrite one menu with clearer categories and tasting notes, without changing the drinks. See whether guests find a suitable choice faster. |

**How to read the technical results:** A *factor* is a pattern shared by several answers. A *loading* tells you how closely an item aligns with that pattern after accounting for the other factors. For example, `0.86` for ease of getting help means it aligns strongly with Welcome; it does **not** mean 86% of respondents were happy. *Communality* is the share of an item’s modeled variation explained by the three factors together. *Congruence* checks whether the item pattern looks similar in the held-out sample, not whether it predicts customer behavior. To prioritize, look next at low-scoring items, comments and observed behavior. Then test one inexpensive change at a time.

## Technical result

**Result.** Parallel analysis retained **3 factors**. Promax rotation revealed the intended Welcome, Comfort and Choice clusters in the exploratory sample. Independently refitting the same three-factor model to the held-out records yielded Tucker congruences of **0.991, 0.990, 0.996** (matched signs and factor order).

## What the questions were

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

## How the analysis was done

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

## Rotated loadings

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

## Diagnostics and limits

- Smallest response-category count per item: 35 (exploration), 16 (holdout). Overall KMO: 0.850 and 0.797. Smallest raw correlation-matrix eigenvalues: 0.232 and 0.271.
- Off-diagonal RMS residual: 0.017 and 0.025. Principal-axis iterations: 23 and 24. Positive-definite repairs: observed 0/2, null 0/100.
- Exploratory factor correlations: Welcome–Comfort 0.41, Welcome–Choice 0.27, Comfort–Choice 0.37. The rotation allows correlations; it does not force the factors to be independent.
- This tutorial recovers structure we intentionally put into synthetic data. Replication across two simulated splits is a stability check, not confirmatory factor analysis, external validation, evidence of a real construct or proof that any recorded practice answers behave similarly. In real work, verify item wording, missingness, sparse categories, factor retention and plausible alternatives before attempting confirmatory validation.

Methods: [Olsson (1979), two-step polychoric estimation](https://doi.org/10.1007/BF02296207) · [Horn (1965), parallel analysis](https://doi.org/10.1007/BF02289447).
