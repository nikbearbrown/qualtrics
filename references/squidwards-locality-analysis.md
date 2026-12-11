# Squidward’s Brewery: What do nearby regulars want?

**Try a low-cost live-music night for nearby weekly visitors.** In this simulated sample, 478/715 (66.9%) in that group put live music first, versus 227/1,085 (20.9%) of everyone else. Only 705/1,800 (39.2%) of the full sample did. Stated preference suggests a pilot, not an attendance forecast.

![Fictional brewery on Huntington Avenue and the distribution of trip times.](../figures/squidwards-huntington-travel-time.svg)

## Who is nearby?

Squidward’s is fictional, located on Huntington Avenue next to Northeastern’s Boston campus. “Nearby” means **a typical one-way trip of no more than 15 minutes**, by the respondent’s usual mode. Unknown stays separate. For the teaching fixture we set the distribution in advance: **80% of all 1,800** are within 15 minutes (**82.1%** of the 1,755 with known time). Counting every unknown as nearby would put the share at **82.5%**. The strict 10-minute cutoff identifies **900/1,800 (50%)** as nearby. These bands are simulated, not routed or inferred from IP.

| Typical one-way trip | Respondents | Share of all |
| --- | ---: | ---: |
| Up to 10 minutes | 900 | 50.0% |
| Over 10 to 15 minutes | 540 | 30.0% |
| Over 15 to 30 minutes | 225 | 12.5% |
| Over 30 minutes | 90 | 5.0% |
| Unknown | 45 | 2.5% |

## Do nearby regulars say they’ll come back?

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

## What would each group want?

Each question allowed one answer. This table shows the most common choice in each group.

| Question | Nearby | Farther away | Nearby weekly visitors |
|---|---|---|---|
| Menu preference | Rotating small-batch beers: 581/1,440 (40.3%) | Snacks and food: 121/315 (38.4%) | Rotating small-batch beers: 285/715 (39.9%) |
| Main barrier | Prices: 483/1,440 (33.5%) | Travel time: 160/315 (50.8%) | Prices: 232/715 (32.4%) |
| First-choice event | Live music: 617/1,440 (42.8%) | None: 112/315 (35.6%) | Live music: 478/715 (66.9%) |

Test attendance on comparable live-music and usual nights. Count nearby weekly visitors and total guests, then compare incremental contribution with the cost of the show. The [paired-night pilot](squidwards-live-music-pilot.md) illustrates how. Test the menu or prices separately so you can tell which change mattered.

## Audit and reproduce

- **Travel time:** “About how long would your usual one-way trip to this brewery take?” Use the bands above. Ask usual travel mode separately if useful. No exact address or IP is needed; network origin cannot substitute for the answer.
- **Visit frequency:** Ask how often people visit breweries, with a separate never category for a real instrument. If they’ve never been to this venue, ask them about a first visit rather than pooling it with repeat intent.
- **What was simulated:** Fixed travel-time quotas and a stronger live-music preference for nearby weekly visitors are built into the teaching data. The script recomputes group sizes, preferences, intervals, and threshold sensitivity without any practice-survey submissions.

From the repository root, with Python 3 and no additional packages:

```bash
python scripts/squidwards_locality_analysis.py --out-dir build/squidwards-locality
python tests/check_locality_analysis.py
```

[Download simulated responses (CSV)](../assets/squidwards-locality-synthetic.csv) · [Review computed results (JSON)](../assets/squidwards-locality-results.json)
