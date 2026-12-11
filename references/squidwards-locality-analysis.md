# Squidward's Brewery: Are local regulars a good first audience?

**Pilot one live-music night for local regulars.** In this teaching example, **266 of 392 local regulars (67.9%)** pick live music as their first-choice event, compared with **340 of 1,408 other respondents (24.1%)**. Local regulars are **21.8%** of the sample and have the highest stated repeat-visit intent: **295/392 (75.3%)**.

The brewery is imagined near Northeastern University's Boston campus. All responses and distances below are simulated; there is no actual business address, IP data, or live survey data.

![Reported distance coverage, six comparisons of intended repeat visits, and the share choosing live music among local regulars versus everyone else. The tables below give the exact values.](../figures/squidwards-locality-segments.svg)

## How many respondents are local?

**Local** means a typical trip of at most 5 miles to the brewery. **Nonlocal** means over 5 miles. **Unknown** stays separate.

- Among the **1,587** respondents with known distance, **838 (52.8%; Wilson 95% interval 50.3–55.3%)** are local.
- Of **all 1,800** responses, **838 (46.6%)** are known local, **749 (41.6%)** known nonlocal, and **213 (11.8%)** unknown.
- The local share of all respondents could be **46.6–58.4%**, depending on how many unknowns are local. These are bounds for the missing distance responses, not a confidence interval.

Defining local as up to **10 miles** increases the known-distance share to **1,187/1,587 (74.8%)**. It still identifies weekly local visitors as a plausible pilot audience: **352/485 (72.6%)** report high return intent. State the distance threshold instead of making it an invisible analysis choice.

## Do local and frequent visitors differ in intent to return?

A **regular** says they visit breweries **weekly or more**; this is not attendance at Squidward's. **High return intent** combines “likely” and “very likely” on a five-choice question about revisiting the fictional brewery in the next 30 days.

| Typical travel distance | Brewery visits | Segment size (% of all) | High return intent | Wilson 95% interval |
|---|---|---:|---:|---:|
| Up to 5 miles | Weekly or more | 392 (21.8%) | 295/392 (75.3%) | 70.8–79.3% |
| Up to 5 miles | Less often | 446 (24.8%) | 263/446 (59.0%) | 54.3–63.4% |
| Over 5 miles | Weekly or more | 149 (8.3%) | 82/149 (55.0%) | 47.0–62.8% |
| Over 5 miles | Less often | 600 (33.3%) | 219/600 (36.5%) | 32.7–40.4% |
| Unknown | Weekly or more | 71 (3.9%) | 49/71 (69.0%) | 57.5–78.6% |
| Unknown | Less often | 142 (7.9%) | 68/142 (47.9%) | 39.8–56.1% |

About **47% of known locals** also visit breweries weekly. Compare within distance before attributing the pattern to frequency: the weekly share is **16.3 percentage points higher for locals** and **18.5 points higher for nonlocals** than their less-frequent counterparts. This is an association in simulated data; the intervals do not account for survey selection bias or test differences between groups.

## What would each audience want?

Each question allows one answer; these are the most frequent answer choices. The [summary JSON](../assets/squidwards-locality-results.json) includes every option and its denominator.

| Question | Local (838) | Nonlocal (749) | Local weekly or more (392) |
|---|---|---|---|
| What would you most like to see on the menu? | Rotating small-batch beers, 344 (41.1%) | Snacks and food, 313 (41.8%) | Rotating small-batch beers, 160 (40.8%) |
| What is your main barrier to another visit? | Prices, 278 (33.2%) | Travel time, 415 (55.4%) | Prices, 129 (32.9%) |
| Which event most interests you? | Live music, 354 (42.2%) | None, 272 (36.3%) | Live music, 266 (67.9%) |

**The audience split matters more than the overall winner.** Live music leads overall with **606/1,800 (33.7%)**, but that is only a plurality. Local regulars choose it **43.7 percentage points** more often than the pooled rest of the sample. Less-frequent locals favor tastings/release nights (159/446, 35.7%); only 88/446 (19.7%) pick live music. Nonlocals are more likely to choose no event (272/749, 36.3%) than live music (185/749, 24.7%). “Everyone else” includes less-frequent locals, nonlocals, and unknown distances; no unknown response is treated as nonlocal.

For the first pilot, book one modest-cost show at the usual price and compare actual attendance and 30-day repeat visits with comparable nights without live music. Track show costs and incremental attendance before repeating it. Feature rotating beers and offer a nonalcoholic option, the second choice among local regulars (89/392, 22.7%). Test price separately if the event attracts people but price remains a barrier.

## Audit and reproduce

- **Distance question:** “About how far would you usually travel to reach this brewery?” Offer 0–2 miles, over 2 to 5, over 5 to 10, over 10, and “Not sure or prefer not to answer.” For real use, explain the purpose and make it optional. No address or precise location is needed. An IP-based location reflects where traffic appears to exit onto the internet, not where a person lives or how far they would travel. Keep it separate from these answers.
- **Frequency question:** “How often do you visit breweries?” Separate weekly or more, monthly, and less than monthly. For a real study, consider an explicit “never” option and keep it distinct.
- **Intent question:** “How likely would you be to visit this brewery again in the next 30 days?” Keep all five response categories; report the top-two grouping alongside the sample sizes. For someone who has not visited, ask about a **first** visit instead of pooling first-visit and return intent.
- **Simulation:** The generator seeds a sizable local-weekly group, gives closer and more frequent visitors higher repeat-visit propensity, and intentionally gives local regulars much stronger live-music preference while other groups are mixed. It makes some distances unknown and never writes the unreported values. The analysis calculates counts, denominators, Wilson intervals, and bounds from the generated rows.

From the repository root, with Python 3 and no additional packages:

```bash
python scripts/squidwards_locality_analysis.py --out-dir build/squidwards-locality
python tests/check_locality_analysis.py
```

[Download simulated responses (CSV)](../assets/squidwards-locality-synthetic.csv) · [Review computed results (JSON)](../assets/squidwards-locality-results.json)
