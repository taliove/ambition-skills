---
name: ambition-verify
description: Review a change independently, compare visual diffs, check regressions and recovery, build repeatable self-tests, or inspect delivery evidence. Read-only by default; fixes require a separate request.
---

# Write the failure criteria first

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task.

Read the [shared contract](../ambition/references/contract.md) first. Review and acceptance are read-only by default; do not change the implementation while verifying. Change test infrastructure only when asked to add self-tests; fix the product only when asked to both fix and verify.

1. Derive expectations and counterexamples from requirements, contracts and tests before reading the diff or author's conclusions. Check results, permissions, state, errors and resource release. Pin baseline and candidate versions; if no diff is supplied, seek comparable artifacts rather than inferring changes. For a visual diff, replay the same input, viewport, theme and state on both. Pair real captures with behavior changes and retest steps. Mark missing or incomparable evidence unverified. Only if a review page is requested, have [design](../ambition-design/SKILL.md) present the evidence in isolation; keep the verdict here.
2. Each criterion needs at least one check that can observe an error. Choose the one most likely to overturn the conclusion: duplicate submissions and out-of-order events, cancellation and recovery, null values, historical data, or cross-platform state. Rerun in an isolated environment within the authorized scope and compare outputs and side effects; before simulating failures, bound the data, resources, stop conditions, and recovery method, and never inject into production. Run [UI checks](../ambition-design/SKILL.md) without changing the interface; for performance, check the measurement criteria and blind samples.
3. When building self-tests, reuse the project entry point and chain install, start, readiness, core operation, assertions, and cleanup into one rerunnable path. Prove it can fail with a known bug or a controlled negative case, then pass on the correct version. When the environment is unavailable, state the gap explicitly; do not substitute a passing result based only on mocks.
4. Report real deviations that would block the user first: trigger input, location, expected vs. actual, impact, and the shortest retest. When a fix is authorized, go through the [bug-fix loop](../ambition-fix/SKILL.md) and re-verify. Report pass, fail, or unverified for each acceptance item; even with no findings, list covered scope and blind spots. Checks not executed cannot support a release decision.
