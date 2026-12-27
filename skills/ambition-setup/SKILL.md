---
name: ambition-setup
description: Calibrate Ambition for an existing or empty repository, or refresh its engineering priorities, constraints and verification paths. Optional, read-only by default. Not installation or scaffolding.
---

# What would prove this project works?

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task. Exception: when the task itself is the answer — a rewrite, recommendation, interview or Grill — give that answer within the limit, including its single decision question, instead of an outcome summary.

For calibration, read the [shared contract](../ambition/references/contract.md). Use only Glob for filenames and Read for relevant files by default. No shell or repository-wide content searches. Never inspect credentials, environment values, private settings or home directories. Start with project instructions, docs, manifests and CI. Installed skills are tools, not product evidence.

1. Trace one priority user outcome to its entry point. Give an input and expected output that would expose a violation of that priority. Cite sources. Flag stale or conflicting guidance. A command alone implies no execution environment. Leave unknowns open. On an empty project, stop at the first missing decision.
2. Map the shortest documented check and real user path to the permitted environment and expected result. Distinguish available, reported and verified. Respect remote-only limits; never fall back locally. Reuse applicable skills, host capabilities and recent closeout evidence. Inherit model and budget choices. Name at most one high-value gap.
3. Return a short brief, not a tool inventory. If authorized and available, have a fresh session locate the entry, check and restrictions from the brief alone. Report discrepancies or mark unverified.

**Ambition dial.** When calibrating, record the level (L0–L3, default L3), which directions count as bold here (for example performance, code size, cost, interaction, simplification), and what a bold proposal must not touch. Ask at most one question about the level; assume L3 when the project gives no signal. Propose one line for project guidance, such as `Ambition: L3 — bold in performance and simplicity; never propose API changes`, and write it only after explicit approval of the diff and destination. Treat the level as an exploration threshold: L0 stays on the minimum path; L3 surfaces the bolder options — an order-of-magnitude path, alternatives, cost — before each route runs the same evidence gate. The level, directions and boundaries are project calibration, not a private preference.

Ask only unresolved, consequential questions, one at a time. Share Grill's budget across stages: normally 0–3, never over 5. Prefer zero writes. Only after explicit approval of a proposed diff and destination, update missing pointers in existing guidance without duplicating sections or changing unrelated text. Never persist private paths, endpoints, identities or preferences. Recheck on rerun; unchanged evidence needs no edit.
