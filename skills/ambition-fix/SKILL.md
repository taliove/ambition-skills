---
name: ambition-fix
description: Diagnose regressions, flaky tests, failing CI, duplicate submissions, or broken recovery paths. Reproduce the problem before fixing it, and stop at diagnosis unless a fix is authorized.
---

# Reproduce the failure before fixing it

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task.

Read the [shared contract](../ambition/references/contract.md) first. Confirm the expected contract and impact, and keep a redacted excerpt of the failing sample, version, conditions, and original error. For production incidents, do only authorized read-only analysis, give isolated reproduction and mitigation advice, and never operate on production directly.

1. Work backward from the error the user sees to the first boundary that deviated from expectations. Reproduce with the same input, state two distinguishable explanations, and change one variable for a controlled comparison. If you cannot reproduce, narrow the conditions, report what you ruled out and the next signal you can collect, and do not change code blindly. For diagnosis only, deliver the evidence, limits of the diagnosis, and minimal retest steps, then stop.
2. Group intermittent issues by order, clock, concurrency, shared state, resources, and environment; record failures/total runs, seeds, and groups. Use controlled scheduling, an isolated clock, or fixed input to make the race replayable; blindly adding waits or retries, or quarantining the failing test, is not a fix.
3. When changes are authorized, turn the minimal counterexample into a **test file that stays in the project and runs automatically next time**; even for a single-file tool, assert from the CLI with the standard library. Temporary commands or examples in a reply do not count as a regression test. Run the test first and confirm it fails because of that defect. Fix the first point where behavior violates the contract while preserving compatibility and error visibility. Include a second input exposing the same cause in the regression test. Rerun it first, then adjacent paths and the full suite. For intermittent issues, replay the original failure conditions, then vary order and concurrency, and report the before/after distribution; a finite run of green results does not mean the failure can never recur.
4. Deliver "symptom → trigger conditions → root-cause evidence → change → red/green results → not covered". If the real issue is that the expectation is undecided, first list the choices that would change behavior; do not change the business contract on the user's behalf.
