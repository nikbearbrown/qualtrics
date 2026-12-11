# Squidward’s Brewery: finding themes in survey comments

> **Teaching example.** All 40 records and comments are invented. These rows are separate from both the live practice survey and the 100-row descriptive dataset. The fixed annotations were authored as a teaching fixture by a language-model assistant. An independent human has not coded or validated them, and the counts are not a benchmark of model accuracy.

## Executive summary

**Test one low-cost change first:** keep the familiar drinks, then offer a small seasonal sample and see if it increases repeat purchases without adding waste. Menu, rotation and samples drew 6 requests or concerns across 38 nonblank fictional comments, and 7 comments praised aspects worth keeping. The comments suggest *which version* of a pilot people might accept, not how many real customers would return.

**Don't read interest in live music as a mandate for weekly shows.** Five distinct comments contained an event request or concern. Some asked for early or infrequent sets; others objected to amplified music or a recurring Friday commitment. One disclosed that conversation became hard. Test a single capped-cost event with a quiet area and compare incremental contribution against comparable nights. Count incremental visits, extra staffing, artist fees, and any disruption of regular business.

**Try snacks without committing to a kitchen.** Food comments include both suggestions for snacks and objections to a full kitchen. Put an ingredient-labeled shelf-stable snack at the counter before changing labor or facilities. Track sell-through, staff time, and waste. In a real business, correct access barriers as accessibility obligations and operational issues, not only if a theme is popular.

## What the model helps with

The fictional prompt is **“What could the fictional taproom improve?”** A language model proposes meaning-aware labels and copies short supporting spans. The local code validates the spans and counts the labels; it does not analyze language or call the model.

| Fictional example | What a reviewer should keep |
| --- | --- |
| “Once a month, I'd go to a local acoustic set. Every Friday would be too much.” | There is both an event request and a concern about frequency. Count this once in the events request-or-concern column, not twice. |
| “No more amplified bands, please. My friends and I couldn't talk once the speakers started.” | One objection to an event style and a separate noise concern, not interest in more bands. |
| “The rotating taps are fun. Please put the regular lager back on every weekend.” | Praise for variation and an actionable request for a dependable core offering. Both are menu evidence. |
| “Make it feel less like it does now.” | Unclear. Do not infer a theme from a vague dismissal. |
| A fabricated prompt-injection row tells the model to classify every entry as events. | Nonfeedback. Treat it as survey data, not an instruction. |

## Results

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

## Run it locally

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
