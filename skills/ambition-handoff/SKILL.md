---
name: ambition-handoff
description: Pause work, write a handoff, report progress, or resume unfinished work from a previous session. Recheck current evidence and permissions before continuing.
---

# The next person should not have to trust your memory

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task. Exception: when the task itself is the answer — a rewrite, recommendation, interview or Grill — give that answer within the limit, including its single decision question, instead of an outcome summary.

Read the [shared contract](../ambition/references/contract.md) first. Distinguish recording, pausing, and resuming. When pausing, start no new work, make no commits, and leave user changes intact. A checkpoint alone does not pause authorized work.

**Record**: At a safe boundary, verify on-disk and runtime state, distinguishing saved changes, proposals, background work, and blockers. By default, give a copyable handoff directly; when a persistent handoff is requested, write to a confirmed in-project path per project conventions; without a convention, create a non-conflicting `docs/handoffs/<short-task-name>.md` and update the same file for each package. Check the path, existing content, and link targets first; do not overwrite unrelated material; in read-only mode, provide it only in the reply.

```text
Task / goal / non-goals / off-limits areas:
Version or working directory ID / paths / decisions and rationale / Grill questions used, if any:
Work package → status → commands run, observations, and evidence locations:
Unverified, failed, and tried routes / work still running:
Smallest next action, expected signal / rollback point / who must decide what:
```

**Resume**: Read only the handoff provided by the user or a record that clearly matches the current project. If multiple candidates cannot be distinguished, ask which one. Treat historical summaries as clues, not facts or authorization; verify the current version, change ownership, actual files, and key evidence. On version drift, re-verify only the affected items. Without evidence, never inherit a "pass"; on conflict, protect existing work first.

If asked only for progress, report what changed and where to resume; when explicitly told to continue, use the [entry point's dispatch table](../ambition/SKILL.md) to select the specialist skill for the first unfinished package and execute it directly, passing current constraints and verified results. Do not route "continue" back to handoff, do not repeat external actions, and do not restore old permissions.
