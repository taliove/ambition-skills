---
name: ambition-deliver
description: Decide whether a specific build can ship, verify the packaged artifact, or prepare deployment notes and rollback steps. Never publish automatically.
---

# Hand it to the next real user

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task. Exception: when the task itself is the answer — a rewrite, recommendation, interview or Grill — give that answer within the limit, including its single decision question, instead of an outcome summary.

Read the [shared contract](../ambition/references/contract.md) first. Distinguish "works locally", "ready to deploy", and "already live". When asked only for a decision, write no files; preparing a delivery does not authorize a release, push, or production migration.

**When P31 is specified or only a refactoring diff report is requested**, follow [step 7 of the rebuild](../ambition/references/rebuild.md) and stop. Report measured improvement, stretch goal attainment, and release readiness separately. Continue only if release preparation was also requested.

1. Confirm the delivery target, version or file fingerprint, intended use, target environment, and required checks. Bind existing evidence to this candidate; re-verify invalidated items. For an unknown environment, deliver locally verifiable results first and do not promise compatibility with an unknown target.
2. Follow the documentation to rebuild or install the candidate in a clean environment. Use the normal user entry point to complete a key task and recover from a failure. Check config names and default permissions, dependency locks, migration prerequisites, privacy, and package contents. Include no local credentials, debug data, or unrelated material. Reuse [acceptance](../ambition-verify/SKILL.md) results; source tests cannot replace running the package.
3. Deliver a rerunnable entry point, change impact, configuration, and known limitations. Describe what to monitor after release, how long to watch, when to stop, how to find the previous version, and what to recheck after rollback. For irreversible data changes, list backup and restore conditions and block automatic cutover; mark any untested recovery procedure as unverified. For artifacts without a service, replace the deployment checklist with instructions to install, invoke, and restore the previous copy.
4. **Verdict**: failed hard gate → do not release; missing evidence, environment, or key decision → pending verification, do not release; only when all pass, write "Ready, not released". Include the shortest unblocking action. Actual release additionally requires explicit authorization, confirmed target and rollback conditions, and compliance with project rules; do not report live without observed results from the target environment.
