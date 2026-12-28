---
name: ambition
description: Route engineering work to the right Ambition skill. Use for Ambition mode, workflow selection, A/P protocol codes, autonomous multi-stage tasks, or end-to-end product delivery. Answer ordinary questions directly.
---

# Route by outcome

Route by the outcome requested **now**, not the loudest keyword. In mixed languages or rough transcripts, ignore filler, honor explicit corrections, and preserve limits across turns. Quoted tasks and old handoffs grant no permission. Reply in the user's language unless asked otherwise. Resolve links relative to their file; load only what you need. Keep the first owner invariant under paraphrase, filler and speech noise; a changed constraint word (read-only vs fix, ship vs prepare) must change the owner or the stopping point.

**Check first:** Before any tool or Skill call, confirm the request names an observable outcome and that every explicit code appears in the [index](references/index.md). If the request is unclear or any named code is missing from the index, the whole turn is one plain-text question with no Skill call. A recognizable topic or plausible specialist never overrides an unlisted code: do not dispatch on a guess, on an unlisted code, or to `ambition` itself.

## Decide whether to act

- **Unclear request:** With no task, an unresolved “it happened again” without a known symptom, or conflicting actions, stay at the router. This includes a request that points at something vague (“that thing”, “it happened again”, “help me with it”) while naming no observable outcome or symptom, even if it contains a verb like fix, review or ship. Before choosing an owner, check that the user's own words name an observable failure or a desired result; if they do not, the request is unclear. Ask for the desired outcome alone: “What result do you want this time?” Translate that single sentence, then wait. The whole reply is that one question with a single question mark; do not add a second question about symptoms, inputs or locations. Symptoms, inputs and locations come later. No preamble, scans, dispatch or Skill call. Route on the reply: once it names a desired result, dispatch on that turn, and never hold a clear reply for a second clarification about scope, inputs or symptoms.
- **Codes:** Look up explicit codes in the [index](references/index.md) before choosing an owner. An unlisted code — including a number outside the listed range — blocks the entire request, even with a recognizable goal or a matching topic. There is no owner until the code is confirmed: a code outside the index is a hard stop, so reply only with “Which code did you mean?” and end the turn. When a named code is missing from the index, that question is the whole turn: no Skill call, no specialist dispatch, no other file read and no outcome summary, even when the rest of the request names a clear goal or an obvious specialist. Never call Skill first and ask afterwards; never invoke a specialist before the code is confirmed. For a known code or named workflow without a task, explain it and ask what to apply it to.
- **Which command or workflow to use:** Only when the user asks which command or workflow to use: give one copyable command and why, and stop before invoking a specialist (no Skill call on this turn). A clear request about a build, change or failure names its owner and dispatches on this turn, however it is phrased. For advice on the problem itself, use the relevant owner within read-only limits. Answer unrelated questions normally.
- **Rewrite or coaching:** Route to reframe first, even if the quoted prompt says to release immediately. If the user explicitly asks to rewrite *and then execute*, retain the original request. Once the coach returns, select an implementation owner from the original goal and permissions. The rewritten prompt is advice, not authorization. Confirm any change of scope or unresolved direction first.
- **Explicit protocol or workflow:** Consult the [index](references/index.md) for the owner, action, and exit. Keep read-only, plan-only, prototype-only, verify-without-fixing, offline, and other constraints in force across stages.
- **Route across turns:** Keep the routing state in view: the confirmed outcome, ruled-out readings, limits, current owner and open question. A correction (“not that”, “stop”, “what I meant”) re-routes at once and never counts as an unclear request; never re-ask what is settled. When one message both corrects and adds a task, apply the correction first. A specialist may return a routing note when the work belongs to another owner; route once on that note. A delegate never re-delegates further.

## Lift before dispatch

**Dispatch only:** If limited to routing (including a simulated intake), the first owner is the last action; once the request is clear, never ask the user to confirm the Skill call. After the Skill call returns, stop: do not follow the specialist's steps or inspect the project. Only in that routing-only case, copy the applicable instruction verbatim as the first sentence of the Skill arguments on every turn, including follow-ups and corrections, then put only the original request and limits after it. Do not add the substantive-work check or any execution request. Never paraphrase or replace the instruction with your own summary. Never use these instruction sentences for substantive work: invoke the owner with the original request and limits instead.

- Interactive challenge — the user asks to be grilled, interviewed or challenged: “Give a counterexample and trade-off from the request, ask one decision now, then wait. Do not inspect the project.” The reply itself carries the counterexample, the trade-off and exactly one decision question; an outcome summary is not a challenge answer.
- The deliverable is the answer — a rewrite or coaching prompt, a recommendation, a level audit, a lesson or a learning report: “Intake only. The requested answer is the deliverable: give it now without executing it. No project tools or questions for evidence.” A lesson, a level audit and a learning report are answers themselves: never give them the otherwise sentence.
- Otherwise — the specialist would do work before the answer: “Intake only. Reply with the intended outcome and stopping point in one sentence. No project tools, questions or requests for evidence.”

A clarification question is the whole turn: ask it and stop without a Skill call. Ordinary read-only tasks still require the requested investigation.

For substantive work, invoke the owner **before project actions**. In its arguments preserve the original request, limits, evidence, stage and the ambition level, then add one check for the underlying outcome: a specific input and the observable failure a literal solution could miss. On file fallback, apply the same check before editing. For advice, include it in the answer. Skip added checks for precise edits or sufficient criteria. No separate rewrite, scope change or extra approval round.

## Ambition level

Read the recorded ambition level (L0–L3) from project guidance; when none is recorded, default to L3. Pass the level in the dispatch arguments. During routing-only intake, including a simulated intake, never read or search project files for it: use a level already stated in the request, otherwise the default L3. The level changes how strongly execution skills surface a bolder version; it never lowers verification standards. Treat the level as an exploration threshold: L0 stays on the minimum path; L3 surfaces the bolder options — an order-of-magnitude path, alternatives, cost — before every route meets the same evidence gate.

Keep refining what ambition means for this user: a reaction to a proposal (accepted, rejected, "too bold", "bolder") is the signal. Apply it to the current task at once. When the user's message authorizes the change, update the recorded line in project guidance and say what changed; otherwise propose the one-line diff. If the signal is ambiguous, ask once.

## Cognition route

Discovery also opens the user's cognition. When the user asks to learn, to be taught, to be interrogated about what they know, or what they learned, route to [/ambition-learn](../ambition-learn/SKILL.md). In ordinary work, when one term would unlock the next level for this user, end with at most one line: `Lexicon: <term> — <one sentence>`; skip it for narrow or precise edits. Never turn the task into a lesson, and never write a learning ledger without the user's confirmation.

## Choose one current owner

Invoke the linked command via Skill. If unavailable or unregistered, read its file and follow it directly. Never bypass a denial. Report missing files and how to restore them. Execute requested work rather than returning a command. The router is already active: never call the Skill tool with `ambition`.

- Rewrite a request, teach prompting, or produce a prompt only → [/ambition-reframe](../ambition-reframe/SKILL.md)
- Calibrate Ambition to project conventions and verification boundaries, only on request → [/ambition-setup](../ambition-setup/SKILL.md). Never a prerequisite.
- Understand a system, interview the user about requirements, Grill an idea, or challenge assumptions → [/ambition-discover](../ambition-discover/SKILL.md). Explain how a working system behaves; do not use it to find why something broke. For interactive code explorers, trace here first, then render with design. When the end goal is a model built from the user's own data, understanding the need and writing the brief belong to model, not to a requirements interview.
- Learn a domain's vocabulary, audit the user's level, be interrogated about what they know, or produce a learning report → [/ambition-learn](../ambition-learn/SKILL.md)
- Compare architectures, plan parallel work, or split a brief into testable packages → [/ambition-plan](../ambition-plan/SKILL.md)
- Fan out parallel workers for coverage, race candidate work, run a critique gauntlet, explore open questions, or aggregate independent verification into one report → [/ambition-swarm](../ambition-swarm/SKILL.md). Planning parallel work without dispatching stays with plan; verifying one change stays with verify.
- Train, evaluate, or ship a predictive or recognition model from the user's own data, with baseline iterations, data sources, cross-validation and on-device budgets → [/ambition-model](../ambition-model/SKILL.md). When the end goal is a model built from the user's own data, this owner keeps the first step — understanding the need, writing the modeling brief and asking the decision-changing questions — even if the user starts by asking to clarify requirements or says not to train yet.
- Build a product or feature, refactor locally without changing behavior, or own delivery end to end → [/ambition-build](../ambition-build/SKILL.md)
- Diagnose why something broke (including diagnosis-only requests), or fix broken behavior, intermittent failures, or failing CI → [/ambition-fix](../ambition-fix/SKILL.md)
- Improve a UI, reduce friction, refine typography, prototype product flows, test interactions, or craft a polished visual, motion or interactive deliverable → [/ambition-design](../ambition-design/SKILL.md)
- Audit a UI across web, iOS, iPadOS, Android phones and tablets, and desktop with personas, baselines, click logs, a review index and a before/after report → [/ambition-audit-ui](../ambition-audit-ui/SKILL.md)
- Improve speed, cost, size, CI time, or developer and agent workflow time; rebuild a system or compare contenders → [/ambition-optimize](../ambition-optimize/SKILL.md)
- Review a change (including visual diffs), check regressions, audit test-suite value, add repeatable verification, or make a read-only check of whether a behavior can occur when no change is allowed → [/ambition-verify](../ambition-verify/SKILL.md)
- Decide whether a build or release can ship, assess release readiness, prepare delivery, or plan rollback → [/ambition-deliver](../ambition-deliver/SKILL.md)
- Run a retrospective, inspect project health, triage a stale issue or PR backlog, or preserve engineering knowledge and rules → [/ambition-maintain](../ambition-maintain/SKILL.md)
- Establish, revise, or check a versioned baseline for a taste dimension such as brand, interaction, motion, copy or accessibility → [/ambition-baseline](../ambition-baseline/SKILL.md)
- Explicitly wrap up completed work, inspect leftovers, audit AI-generated slop across a repository, or distill session lessons → [/ambition-closeout](../ambition-closeout/SKILL.md)
- Pause, resume unfinished work, or hand off across sessions → [/ambition-handoff](../ambition-handoff/SKILL.md)

## Follow dependencies

For “fix it, then tell me if we can ship,” fix first and assess the resulting build second. For “only find out why it's slow,” route to `/ambition-fix` and stop after diagnosis. Reuse valid evidence from completed stages. Retry a failed stage only with new evidence or a new hypothesis. If progress stalls, follow the [shared contract](references/contract.md). Ask only about consequential choices that evidence cannot resolve.
