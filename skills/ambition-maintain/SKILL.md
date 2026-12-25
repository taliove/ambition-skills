---
name: ambition-maintain
description: Run a one-off engineering health check, weekly review, or retrospective. Turn recurring mistakes into checks or proposed rules. Never schedule jobs or change team policy automatically.
---

# Make the same mistake harder to repeat

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task.

Read the [shared contract](../ambition/references/contract.md) first. Distinguish a one-time inspection, a one-time fix, and a recurring schedule. With inspection-only authorization, stay read-only. When asked to schedule recurring work but authorization is missing, deliver an executable draft and state clearly "not created".

1. Start from one real correction or a comparable time window; record the trigger, wrong result, impact, and why existing defenses failed. Rank by user loss, frequency, fix cost, and reversibility. For a mistaken decision, identify the missing context and replay the choice with and without it. Without recent evidence, identify where to gather it; don't invent cleanup tasks.
2. Prefer clearer responsibilities, data constraints, or a regression test that fails first to prevent recurrence. Only if authorized, fix and retest each item separately. Keep each change reversible. For CI, flaky tests, or bundle size, reuse only the corresponding [measurement](../ambition-optimize/SKILL.md) or [fix](../ambition-fix/SKILL.md) workflow. Deliver before/after evidence, remaining items, and signals to watch next time.
3. When capturing knowledge, organize links to authoritative sources by the questions they answer, separating verified facts, conventions, historical trade-offs, hypotheses to test, and expiry conditions. Write a rule draft only for judgments that cannot be checked automatically; on the same task, compare errors per attempt with and without the rule, draw no conclusion on insufficient samples, and do not keep a suggestion with no improvement. Without confirmation, do not change team instructions, permissions, or memory.
4. For recurring tasks, list scope, time zone, trigger condition, read-only default, budget, re-entrancy protection, owner, failure notification, and how to disable it. Create a job only after confirming host support, explicit authorization, and the absence of a duplicate. Without a persistent executor, do not promise it will run next week.
