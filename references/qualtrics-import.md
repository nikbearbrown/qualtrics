# Northeastern Qualtrics import contract and release checks

## JSON contract

Top-level: `title` (human-facing title), `intro` (plain-language voluntary participation, intended use and contact; do not promise anonymity until verified), `blocks` (list of named blocks). Each block has `title` and ordered `items`. Each item requires:

- `id`: stable export tag such as `understanding`, starts with a lowercase letter, contains only lowercase letters, digits or underscores, and is globally unique.
- `type`: `single` (radio), `dropdown` (reserve for long familiar categorical lists), `multi` (checkboxes), or `text` (optional essay).
- `prompt`: respondent-facing plain text. `analysis`: decision/table and denominator intent.
- `level`: `nominal`, `ordinal`, or `text`; choose deliberately. Never store ordinal positions as equal-interval measurements without a justification.
- Closed items need `choices`: list of objects with `label`, unique positive integer `code`, optional `status` (`substantive` by default, or `not_sure`, `not_applicable`, `prefer_not_to_say`), optional `exclusive: true` for multi only. Put special labels last; order substantive codes ascending for ordinal items.
- Optional `verify`: list of plain-language checks or builder-only changes (display logic, force response with justification, numeric units and validation, translated labels, recoding, or similar). Do not put unsupported settings at the top level or encode them as import syntax. For numeric input use a text-entry draft plus a required prelaunch builder check; never claim numeric validation is in the TXT.

The generator uses UTF-8 Advanced TXT with one tag per line, stable export IDs, supported question types and explicit recode values. It rejects tag delimiters in user fields and emits no scripts, HTML markup, respondent data, credentials or publishing settings. It creates a readable review copy with type, codes, purpose, and open checks. TXT import does not configure exclusive answers, branching, anonymity, forced response, collaboration, or publishing.

## Import and verify in the institution's instance

1. Create a **new blank Survey**. In its Survey tab choose **Tools → Import/Export → Import survey** and upload the TXT. TXT appends to the project. Do not import into a live or existing survey unless asked. In the new draft remove only its untouched blank placeholder after confirming the imported block is present. This is not a QSF; do not use the catalog's QSF-only importer.
2. Compare the respondent preview and the editor against the review copy: number/order of questions, intro, every choice, radio vs checkbox, text field, and no placeholder. In the builder set the exclusive options, any routing/validation and all intended response requirements. Leave questions optional unless there is a defensible reason to require one.
3. If intended anonymous: **Survey options → Security → Anonymize responses**. Avoid individual invite links/authentication or embedded identifiers for anonymous evaluations. Decide with the owner who can access raw metadata, the aggregate reporting rule for small groups, and where follow-up signups go (a separate unlinked form). Add the institutional contact/disclosure required for the project. Verify privacy with a test export; do not claim the policy is met just because a switch is on.
4. Run realistic preview paths on mobile/desktop and by keyboard. Dry-run the export: columns and tags, numeric labels, unchecked vs skipped/routed vs N/A, no IP/contact fields, expected recodes and denominator calculations. Record any export limitation explicitly. Test that choosing None clears an otherwise selected choice. Use only fictitious tests before launch, not actual student data.
5. For feedback, choose **Preview → Share Preview** with institutional-only, read-only access if available. No editor invitations or public change by default; an address alone does not prove project permissions. Keep review links separate from the live link. After explicit publish approval, use **Distributions → QR Code** and verify that scanning takes a phone to the live anonymous link; send that same link in chat for people already on phones.

## Primary references

- [Qualtrics: Import & Export Surveys](https://www.qualtrics.com/support/survey-platform/survey-module/survey-tools/import-and-export-surveys/)
- [Qualtrics: Survey protection](https://www.qualtrics.com/support/survey-platform/survey-module/survey-options/survey-protection/)
- [Qualtrics: Collaboration and preview](https://www.qualtrics.com/support/survey-platform/my-projects/sharing-a-project/)
- [Qualtrics: QR Code](https://www.qualtrics.com/support/survey-platform/distributions-module/web-distribution/qr-code/)
- [Northeastern Qualtrics policy](https://qualtrics.northeastern.edu/qualtrics-policy/)
- [CDC: measuring training effectiveness](https://www.cdc.gov/training-development/php/about/evaluate-training-measuring-effectiveness.html)
