---
name: ambition-plan
description: Compare architectures or technologies, break work into testable packages, plan parallel assignments or migrations, and design experiments that can rule out an approach. Plan only by default.
---

# Split by verifiable outcomes, not by job role

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task. Exception: when the task itself is the answer — a rewrite, recommendation, interview or Grill — give that answer within the limit, including its single decision question, instead of an outcome summary.

Read the [shared contract](../ambition/references/contract.md) first. Work backward from the first thing the user wants to achieve to the shortest end-to-end path. Keep an already clear goal as given; when evidence is missing, check read-only first. Stop at the plan by default. For an explicit protocol, follow its [action and exit](../ambition/references/index.md) within the original permissions. Never report a proposal as a verified result.

1. Lock down inputs and outputs, data ownership and lifecycle, permissions, error semantics, quality floor, and non-goals. If the old implementation did not exist, which contracts would still have to hold? Compare reusing the current system, partial replacement, the simplest new design and the boldest defensible option; list the benefit ceiling, irreversible points, migration cost, and rollback; never rewrite just because you can. Mark the bold option proposed unless the authorization already covers it.
2. For technical disagreements, first design the cheapest experiment that could rule out a route: isolation conditions, control, observation, resource cap, and stopping point. Without an actual run, mark it "to be tested". Ask the user to resolve differences in priorities; recommend one option and state clearly what you give up.
3. Each package is an independently demonstrable capability. Write its input → output, prerequisite packages, single owner and write scope, acceptance command or user action with expected result, failure risks, and rollback point. Plan the first slice across a real system boundary, then cover exceptions and migration. State the earliest demo, critical path, investigations that can run in parallel, and merge order. Assign each specialist a counterexample to check; do not assign shared files to multiple people at once.
4. Dry-run in dependency order: acyclic, no dangling inputs, every hard criterion owned; list integration checks, exclusions, and open decisions. For a small task, deliver only one decision and its evidence; do not expand into a matrix.
