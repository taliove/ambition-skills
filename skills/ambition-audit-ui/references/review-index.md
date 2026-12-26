# Review index: one source of truth for every finding

Keep exactly one index for the audit. Every persona, critic, fixer and report reads from it and writes back to it. Do not keep findings only in prose, chat or a screenshot folder.

## File and fields

Store the index as `audit/index.json` (a list of findings) and render it to an HTML table for people. Each finding uses these fields:

| Field | Meaning |
| --- | --- |
| `id` | Stable ID such as `UI-001` |
| `title` | One-line statement of the problem |
| `category` | One category from the checklist |
| `severity` | blocker, high, medium, low |
| `confidence` | high, medium, low |
| `persona` | Persona or personas that observed it |
| `platform` | web, ios, ipados, android, android-tablet, windows, macos, tv, spatial |
| `device` | Device, viewport or window size and orientation |
| `screen` | Screen or route |
| `baseline_id` | Baseline where the problem was observed |
| `evidence` | Screenshot paths and click-log step numbers |
| `expected` | The cited principle or standard and what it requires |
| `observed` | What actually happened |
| `suggestion` | Smallest change that would resolve it |
| `status` | open, accepted, fixed, verified, rejected, wontfix |
| `fix` | Commit, file or change reference once fixed |
| `verified_by` | Fresh reviewer and the baseline ID of the recheck |
| `created`, `updated` | ISO dates |

## Status flow and dedupe

- `open` to `accepted` when a critic confirms the finding; `fixed` when a change is in the candidate; `verified` when the same baseline conditions pass after the fix.
- `rejected` needs a reason and the evidence that overturned it. `wontfix` needs a reason and an owner decision.
- Merge duplicates with the same root cause into one finding and list every platform and persona it affects. Keep one ID; do not renumber.
- Link the fix back to the finding ID and the finding to the baseline and evidence. A finding without an evidence path and a cited principle is not accepted.

## Cross-review rules

- A critic agent that did not produce the finding validates it: check evidence, check the cited principle, check the observed consequence, set severity and confidence.
- After a fix, a fresh reviewer (not the fixer, not the original observer) re-runs the baseline and marks `verified` or returns the finding to `open` with a new observation.
- The owner merges the index, resolves conflicts between slices, and checks that every finding has a status and every fixed finding has a verification.

## Rendering

Render the index to one HTML page with filters for category, severity, platform, persona and status, and a search box. The report embeds the same data; do not maintain a second hand-written list.
