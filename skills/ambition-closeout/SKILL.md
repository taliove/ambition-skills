---
name: ambition-closeout
description: Wrap up completed work, assess cleanup across a repository, audit AI-generated slop, trim redundant instructions, or distill session lessons. Read-only unless specific changes are authorized.
---

# Leave less work for next time

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task. Exception: when the task itself is the answer — a rewrite, recommendation, interview or Grill — give that answer within the limit, including its single decision question, instead of an outcome summary.

Read the [shared contract](../ambition/references/contract.md). Start with the task diff, available conversation and verification evidence. For a repository-wide request, also inspect project guidance, generated files and references beyond the diff. Report coverage gaps. Inspection never grants permission to delete, persist knowledge or change policy.

**AI-slop audit (repository-wide, read-only):** When asked to audit generated code, inspect the whole surface, not a sample. Look for tests that can never fail, wrapper layers with no effect, comments that restate code, obsolete compatibility paths, handling for impossible states, and the same business rule implemented twice. Merge duplicates so each location is reported once. Have an independent pass try to prove each finding must stay: check call and import references plus configuration files, entry points, build scripts, dynamic loading, and published or downstream consumers. Report category, exact location, approximate removable size, risk tier, coverage gaps, and real bugs found, without editing anything. Size is scope, not a target.

1. **Clean.** Separate task leftovers from deliverables, evidence and pre-existing work. Verify ownership and consumers. Untracked is not disposable. Preserve uncertain files.
2. **Simplify.** Challenge redundant helpers, dependencies and obsolete paths. Name a behavior a simpler version could break.
3. **Distill.** Check prompts, docs and comments for stale or duplicate instructions. Keep one authoritative source. Preserve rationale, exceptions, safety constraints and licenses. Judge compression by replaying behavior, not lines removed.
4. **Learn.** Trace a correction or repeated effort to missing context. Prefer a regression test — or a reproducible eval when the failure is in instructions, skills or tools — then automation or existing docs. When a lesson changes a taste rule, propose a versioned [baseline](../ambition-baseline/SKILL.md) diff instead of editing the baseline here. Use [maintenance](../ambition-maintain/SKILL.md) for rule experiments. Keep preferences private; discard one-off details.
5. **Compound.** Pick the highest-return improvement. Give its evidence, destination and retest. Ask at most one question about adopting that action alone. Never bundle separate approvals; leave other findings as observations. If nothing is worth keeping, stop without a questionnaire.

Only apply explicitly authorized changes within named limits. Compare before and after with a counterexample. Distinguish completed, proposed and unverified work. Never start another closeout.
