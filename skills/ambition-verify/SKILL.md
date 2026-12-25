---
name: ambition-verify
description: Review a change independently, check for regressions, verify recovery, build repeatable self-tests, or inspect delivery evidence. Read-only by default; fixes require a separate request.
---

# Write the failure criteria first

Read the [shared contract](../ambition/references/contract.md) first. Review and acceptance are read-only by default; do not change the implementation while verifying. Change test infrastructure only when asked to add self-tests; fix the product only when asked to both fix and verify.

1. Derive success conditions and counterexamples independently from the requirements, existing contracts, and test expectations before reading the diff and the author's conclusions. Pin the baseline and candidate identity; when no diff is provided, find a comparable version or real artifact and do not invent changes. Along the call chain, check business results, permission boundaries, state consistency, error propagation, and resource release.
2. Each criterion needs at least one check that can observe an error. Choose the one most likely to overturn the conclusion: duplicate submissions and out-of-order events, cancellation and recovery, null values, historical data, or cross-platform state. Rerun in an isolated environment within the authorized scope and compare outputs and side effects; before simulating failures, bound the data, resources, stop conditions, and recovery method, and never inject into production. Run [UI checks](../ambition-design/SKILL.md) without changing the interface; for performance, check the measurement criteria and blind samples.
3. When building self-tests, reuse the project entry point and chain install, start, readiness, core operation, assertions, and cleanup into one rerunnable path. Prove it can fail with a known bug or a controlled negative case, then pass on the correct version. When the environment is unavailable, state the gap explicitly; do not substitute a passing result based only on mocks.
4. Report real deviations that would block the user first: trigger input, location, expected vs. actual, impact, and the shortest retest. When a fix is authorized, go through the [bug-fix loop](../ambition-fix/SKILL.md) and re-verify. Report pass, fail, or unverified for each acceptance item; even with no findings, list covered scope and blind spots. Checks not executed cannot support a release decision.
