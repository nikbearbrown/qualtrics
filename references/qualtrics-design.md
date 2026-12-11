# Bring a design.md to Qualtrics

The design brief controls **appearance only**. Supply it beside the survey brief or questionnaire. The skill reads the brief, reports conflicts or unsupported settings, and returns a `look-and-feel.md` styling checklist plus the regular separate Advanced TXT and survey audit. The TXT cannot import themes, CSS, logos, accessibility behavior, or asset permissions.

## Presets

| Role | Squidward’s Brewery | Northeastern (optional for authorized surveys) |
| --- | --- | --- |
| Page | Warm cream `#F8ECDA` | NU Canvas `#F6F6F4` |
| Question cards | White `#FFFFFF` | White `#FFFFFF` |
| Text | Navy `#172D4D` | NU Cool Black `#1E2028` |
| Main action and focus | Navy `#172D4D` with white text | NU Red `#C8102E` with white text; cool black outline on light surfaces |
| Secondary surfaces | Painted blue `#75B3DC`, leaf green `#77A055`, and pink `#F0ABB9` with dark text | Digital Gray `#E0E0E0` with cool black text |
| Type | DM Sans where offered; legible default sans serif otherwise. Reserve Fraunces for the wordmark. | Institution theme or a legible sans serif fallback. Do not upload a typeface without permission. |
| Logos | Optional fictional mascot; always keep the name as text | Use an authorized university/unit asset only when authorization is established; otherwise omit. |

The brewery keeps its own colors and is not presented as an official Northeastern survey. The optional Northeastern preset follows the [Northeastern Brand Center color guidance](https://brand.northeastern.edu/design-and-experiences/design/color/). Use the theme supplied by the institution when the exact design settings are locked.

## Input and handoff

Start with [the example design.md](../assets/survey-design-example.md), or give the skill a free-form Markdown brief. When a value is unspecified, prefer the named preset, not a guessed brand. Translate the brief into a table with **Element, Requested setting, Actual Qualtrics control, Verification test**. List unknown or unavailable controls rather than inventing them. If a live project is authorized for editing, inspect **Look and feel → Theme / Style** and apply only supported settings. Qualtrics documents [fonts, colors, and styling](https://www.qualtrics.com/support/survey-platform/survey-module/look-feel/fonts-and-colors/) and notes that custom CSS differs across layouts.

Check mobile and desktop, keyboard focus, visible answer states, error and disabled states, and actual foreground/background contrast. Do not rely on color alone. Keep validation, branching, privacy, publication state, and the question text unchanged unless the user separately asks to change them. Do not paste third-party code or hotlink private assets into a form. No live styling or publishing is necessary to generate the checklist.
