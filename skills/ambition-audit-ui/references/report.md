# Report: before and after, with reasons and evidence

Deliver one isolated offline HTML page as the audit report. A PDF export (print to PDF) is optional. Do not modify the product from this step, and do not depend on network resources; the page must open offline.

## Required sections

1. **Scope and method.** What was audited, the build or version, the date, the baseline IDs, the personas and the platform slices that ran. Say what the audit did not cover.
2. **Device matrix.** The matrix from the device-matrix reference with status per row: covered, blocked, or not in scope. List blocked combinations with the reason and the smallest next action.
3. **Summary.** Counts by category, severity and status. Separate blockers and high-severity findings from polish, and separate measured observations from aesthetic opinions.
4. **Review index.** The same data as the review index, filterable by category, severity, platform, persona and status, with a search box.
5. **Per finding.** For each accepted, fixed or verified finding:
   - Before and after evidence in the same state, viewport or device, theme and data: side-by-side or a draggable comparison of screenshots, with the click-log step numbers.
   - **What changed:** the concrete change (file, component, token, wording, interaction).
   - **Why:** the observed consequence and the cited principle or standard (Apple HIG including iPadOS, Material 3, WCAG, platform convention).
   - **Verification:** the fresh reviewer, the baseline ID of the recheck and the result.
6. **Untested items.** Every blocked combination and every control or flow not covered, with the reason.
7. **Rerun commands.** The exact commands or scripts to replay a baseline and regenerate the index and report.

## Honesty rules

- Compare only same-state evidence. If the viewport, theme, data or device differs, label the pair as not comparable and say why.
- Do not cherry-pick a passing screenshot for a finding that failed elsewhere. Show the failing state and the fixed state.
- Label observations, simulation assumptions and unknowns separately. Do not claim higher user satisfaction without observing real users.
- A finding that was not rechecked is not marked verified. An untested platform is not covered.
- Keep the report readable at desktop and narrow widths, in light and dark themes, and with the keyboard path working.

## Format notes

- One self-contained HTML file with inline CSS, data and images (or relative local image paths inside the report folder). No external fonts, scripts or trackers.
- Put the summary and the highest-severity findings first; keep detail behind expandable rows.
- Include the baseline IDs and evidence paths so a reviewer can reopen any claim.
