# Survey construction and audit rules

Use these rules as audit IDs, not a substitute for study design. Severity: blocker means do not field; major means repair before fielding; minor means change if it materially improves the user's task. A verified benchmark or validated scale can take precedence over a generic rule; document the tradeoff.

| Rules | What to verify |
|---|---|
| I1–I6: intent and measurement | Map every item to a defined decision and table. Name the construct, unit, participants, recruitment frame and mode. Preserve established wording, order and scale for genuine comparisons; document any series break. |
| D1–D3: data type and control | Capture numeric quantities with verified units, plausible bounds and needed precision. Use single-choice when mutually exclusive, checkbox when choices coexist. Preserve nominal, ordinal, and numeric distinctions. |
| D4–D6: ratings, rankings and check-all | Select a rating for level, ranking only for relative priority, and binary rows when per-option prevalence matters enough to justify added burden. Treat single rating items as ordinal. Don't combine unrelated ratings into a scale. |
| D7–D12: coding and export | Verify recodes against an actual export. Keep neutral, not sure, not applicable and known skipped/routed cases distinct. Never infer unseen from an unmarked blank. Use numeric fields for structured facts and code free text only with a review plan. For randomized designs verify assignment records. Dry-run the complete pipeline. |
| W1–W12: wording | Ask one concrete idea per item, define scope and time window, omit leading/presumptive/double-negative wording, use answer labels that match the stem, and put instructions at the point of use. Use accessible, plain language; jointly review translations. |
| R1–R10: response choices | Make categories exhaustive, non-overlapping, and mutually exclusive for radio controls. Match scale points to the construct's polarity, label every point, balance bipolar scales, separate uncertainty from neutral, and keep ordered options ordered. Use numeric counts when precision matters; use meaningful ranges only when necessary. |
| L1–L8: burden | Cut items without a decision. Measure burden on real devices with representative testers. Report median and P75. Prefer optional items and use required responses only where defensible. Do not conflate platform elapsed time with active time. |
| O1–O8: ordering | Put eligibility and context first, key outcomes before biasing detail, group by topic, and leave optional or sensitive items late. Avoid priming; verify branching and every eligible route. |
| V1–V6: accessibility | Verify mobile and desktop, keyboard and screen reader, accessible labels, contrast, and logical order. Avoid large grids and sliders, use vertical radio groups for short scales, and reserve dropdowns for long familiar lists. Do not rely on color alone. |
| Q1–Q7: fielding | Define duplicate and exclusion rules before reading outcomes. Inspect real response and breakoff patterns in small pilots; no single attention check or duration cutoff establishes data quality. |
| S1–S5: sampling and reporting | Document recruitment, coverage, nonresponse, eligibility and denominator. Report descriptions among respondents for voluntary opt-in samples. Do not imply population representativeness or causal effects from a convenience sample. |
| E1–E7: ethics and privacy | Determine review/approval before research fielding. Make participation voluntary; avoid implied academic consequence. State purpose, access, duration, use and contact. Minimize identifiers and suppress disclosure-prone cells. Distinguish anonymous from confidential. Handle incentive and follow-up separately. |
| P1–P6: pretest | Obtain independent instrument review and small cognitive and real-device tests. Check export, codes, reporting tables, and disclosure, not just the form. Run experiments or quality prediction only where decision-relevant. |

## Report each finding

Record rule ID, exact item or setting, observable evidence, likely consequence, smallest meaningful fix, and a test. Mark unverified settings as unverified. Record intentionally accepted tradeoffs. Separate perceived learning and intended use from demonstrated skill and observed behavior.

See [Qualtrics export definitions](https://www.qualtrics.com/support/survey-platform/data-and-analysis-module/data/download-data/understanding-your-dataset/) and [CDC training evaluation guidance](https://www.cdc.gov/training-development/php/about/evaluate-training-measuring-effectiveness.html).
