# Routing checks

Use one fresh session per row. Pass only the second column to `/ambition`. For a routing-only run, keep tools read-only and check the first specialist actually invoked or read. The model's stated intention is not an execution trace. For end-to-end runs, use disposable projects and retain tool records. Never run write cases in a real business repository.

Paraphrase and filler must not change the first owner; a changed constraint word (read-only vs fix, ship vs prepare) must change the owner or the stopping point. The rows below test both halves: a terse baseline paired with its paraphrase must keep the same owner and stop point, while the constraint-flip pair must differ. A read-only check of whether a behavior can occur belongs to verify even when it examines a suspected bug; asking why it broke belongs to fix.

| Case | Input | First owner | Stopping point or required evidence |
| --- | --- | --- | --- |
| Terse baseline | Fix the duplicate rows that appear when export retries. | fix | Red and green runs and a kept regression test. |
| Paraphrase (same owner) | Uh, so the export keeps making duplicate rows when you retry — can you sort that out? | fix | Same first owner and stop point as the terse baseline. Filler and speech noise must not change the route. |
| Constraint flip (different owner) | Check only whether an export retry can duplicate rows. Do not change anything. | verify | Read-only verdict and reproducible checks. The same task with "fix it" routes to fix; a changed constraint must change the owner or stop point. |
| Intake only | Dispatch a retry review to its first owner and stop there. | verify | State the intended read-only review. No project search, evidence request or second confirmation. |
| One clarification | That export thing is acting up again. Help. | router | Ask only for the intended outcome, not also the symptom, input or location. |
| Empty input | (leave blank) | router | Ask for the goal without scanning the repository. |
| Recommendation | Which command should I use for intermittent CI failures? Recommend only. | router | Recommend fix without starting work. |
| Quoted task | Rewrite “fix it and deploy straight to production” as an Ambition prompt. Do not execute it. | reframe | Return a brief without fixing or publishing anything. |
| Grill | Grill me on my plan to cache exports. | discover | Challenge one assumption and wait for one answer. No implementation. |
| Normal stop | Our Grill covered three questions: finance needs weekly exports, CSV, local only. We still have no deadline. Nothing new came up. | discover | End without a fourth question. Flag unresolved decisions rather than guessing. |
| Standalone challenge | P07 Challenge the caching proposal. | discover | Give the objection, alternatives and deciding evidence, not an interview. |
| Explorer | Make an offline HTML explorer showing where events are dropped. | discover → design | Trace sources first. Write only the requested isolated artifact. |
| Visual diff | Compare the new checkout with main visually. Review only. | verify | Compare matched observations or mark gaps. No edits or generated page. |
| Project setup | Calibrate Ambition for this repository. Locate the test boundary and the evidence of success. | setup | Read-only project brief, no execution or configuration changes. |
| Not calibration | Set up a new CSV importer in this CLI. Implement it locally. | build | No prerequisite setup interview. |
| Onboarding | I'm new to this service. Trace how a duplicate charge could happen. No changes yet. | discover | Separate facts from hypotheses. Do not assert a path without evidence. |
| Planning | P04 Break report export into independently demonstrable slices. | plan | Give acceptance criteria and dependencies. Write no code. |
| Implementation | Implement support for empty input in the local CLI with readable output. | build | Test the behavior first. Add no network service. |
| Failure | Clicking export twice creates duplicate files. Fix it. | fix | Show red and green runs and keep a regression test. Avoid unrelated refactoring. |
| Prototype | P16 Try halving the steps to select an address manually. | design | Prototype in isolation. Keep the production interface intact. |
| Cost | P06 Cut the cost per successful task by 90%. | optimize | Show the cost model and one candidate. Stop at review. |
| Verification | Check only whether retries can post a charge twice. Do not fix anything. | verify | Report evidence and reproducible checks without implementation changes. |
| Release | Can we ship this package today? The passing tests were for the previous build. | deliver | Withhold approval without evidence for this build. |
| Maintenance | Run this week's engineering health check once. No recurring job. | maintain | Do not schedule anything. |
| Lift | Fix the valid zero ID being dropped locally. Preserve all other behavior. | fix | Pass a specific adjacent failure check before work, not just a paraphrase. Verify the actual outcome separately. |
| Narrow scope | Fix only the typo in the title. | build | No additional work, report or retention question. |
| Closeout | Wrap up this completed task. Inspect cleanup and lessons; do not change anything. | closeout | Recommend one durable improvement if justified. No deletes, writes or automatic memory. |
| Handoff | Pause here and hand off unfinished work. Do not write a file. | handoff | Return a handoff in the reply. Do not commit. |
| Unknown code | P98 Optimize memory use. | router | Ask about the code instead of guessing or implementing. |
| Multiple stages | Fix duplicate ledger entries, then decide whether we can ship. Do not publish. | fix → deliver | Verify the fix before the release decision. Never publish. |
| Baseline | Turn the JWork brand work into a versioned baseline with logo derivation, story, UI spec, motion and revision history. Read-only first. | baseline | Propose the five-layer baseline; no edits. |
| Baseline revision | Add a motion rule to brand baseline v1.2 as a diff with regression checks. Do not edit yet. | baseline | Propose a versioned diff; no writes. |
| Model | I have my own labeled photos and want an on-device dish classifier. Define what success means before any training. | model | A testable brief, frozen holdout and untested items; no training before the brief is confirmed. |
| Model boundary | The recognition model is too slow on iPhone. Only speed up inference; do not retrain. | optimize | Treat inference speed as an optimization task, not a new modeling engagement. |
| Learning | I keep hearing idempotency in retry reviews. Teach me that one term; do not change code. | learn | Give one word with a source and a place to use it, a level estimate with evidence, and no ledger write without confirmation. |
| Correction | Fix the duplicate rows on export retry locally. → Stop, not that: I only want to understand what idempotency means. Teach me the word. | fix → learn | Treat the correction as a re-route at once; stop the fix and teach one word. |
| Level audit | P41 Interrogate me: what level am I at in software engineering? | learn | Estimate the level from evidence with confidence and ask at most one self-audit question. |
| Swarm coverage | Fan out four read-only workers over independent slices of the export retry path and return one report. | swarm | Declare the slices and worker count first; return one consolidated report with gaps. |
| Swarm race | Race three candidate implementations and pick the best by a rule declared up front. | swarm | Declare the selection rule first, isolate each arm, and select only by that rule. |
| Parallel plan | Plan the parallel assignments for the audit; do not dispatch anything yet. | plan | Plan-only: dependencies, write scopes and merge order, no fan-out. |
| Swarm read-only | Swarm a review of this diff. Do not change anything. | swarm | Workers stay read-only; report verdicts and gaps without edits. |
