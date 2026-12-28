# Ambition Skills

**English** · [中文](README.zh-CN.md)

A set of project skills for Claude Code that turns an engineering request into work you can verify.

```text
/ambition Fix duplicate rows when a report export retries. Prove it with a failing test first. Don't deploy.
```

The important part of this request isn't “fix the export.” It's what happens on the second attempt. Ambition asks for evidence at that boundary, carries your constraints through each step, and stops before deployment.

Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack). Runs independently. Start with **`/ambition`**; you don't need to memorize the other commands.

[Install](#install) · [First run](#your-first-run) · [Comparison](#a-pelican-on-a-bicycle) · [Skills](#choose-a-skill) · [Protocol](#the-ambition-protocol) · [Contributing](#contributing) · [License](#license)

## Install

Already installed? Skip to [your first run](#your-first-run). Choose **one** installation method per project. Install the full suite: the router links to sibling skills, and specialists share a contract.

### With npx (recommended)

Run from the **target project root** with Node.js 22.20+ and Git. No GitHub sign-in is required for this public repository:

```sh
npx skills add taliove/ambition-skills -p -a claude-code --skill '*' --copy
```

Review the proposed changes before confirming. `-p` selects this project, `-a claude-code` targets Claude Code, and `--copy` installs files rather than symlinks. Keep `'*'` quoted. `--all` would also select every other agent and skip confirmation.

```sh
npx skills list -a claude-code
```

Look for `/ambition` and its specialists (listed without the slash). The [Vercel Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) manages the project installation and `skills-lock.json`. It fetches the GitHub version, not unpublished edits. To try a local checkout, replace `taliove/ambition-skills` with its absolute path. Review the lockfile before sharing it; local paths can identify your machine.

### Offline or checksum-verified install

Use this option if you cannot access GitHub, want to avoid third-party tooling, or need the kit's checksum and conflict checks. Use a trusted checkout or unpack the team ZIP into an empty directory outside the target project. Verify the ZIP digest through a trusted channel first. The bundled checksums detect changes, not who made the archive.

From the checkout root or the extracted `ambition-kit/` directory, run the following with **Python 3.10+** (standard library only, macOS/Linux shell):

```sh
project='/absolute/path/to/existing/project'
python3 -I kit.py install "$project"
python3 -I kit.py check "$project"
```

The installer copies only the listed skill files and license into the project's `.claude/skills/`. It runs offline and leaves global settings, project instructions, and hooks alone. `check` is read-only. Using the installed skills requires no Python, pstack, or background service.

## Your first run

Open a fresh Claude Code session at the **target project root**. Try a request that should change nothing:

```text
/ambition Which command should I use for a flaky CI test? Recommend only.
```

Expect a recommendation for `/ambition-fix`, not a test run or an edit. With no arguments or prior context, `/ambition` asks what you want to accomplish. You can ask in English or Chinese.

**Optional:** Run `/ambition-setup` to identify what matters here, where verification is allowed and one gap worth closing. It inspects the project without running tests or writing files by default. Rerun after a major change, or skip it and use `/ambition` directly.

If the command is missing, check the working directory, reopen the session, and look for disabled skills or a personal command with the same name. Claude Code decides when to invoke a skill in ordinary chat. Use the slash command to select it explicitly. See [how Claude Code discovers skills](https://code.claude.com/docs/en/skills).

## A pelican on a bicycle

<!-- baseline:start -->

**v0.2.12 · a wooden spoon · golden stars on the spokes** · [Round evidence](https://github.com/taliove/ambition-skills/blob/v0.2.12/evals/latest/report.json)

Router: 116/116 conversations. Visual checks: 0 improved, 4 unchanged. Left: baseline. Right: Ambition.

↓ A / B / C / D

![v0.2.12 · a wooden spoon · golden stars on the spokes](https://github.com/taliove/ambition-skills/releases/download/v0.2.12/pelicans.png)

<!-- baseline:end -->

**Historical comparison · Preview 2**

Three models, one request: **draw a pelican riding a bicycle as a standalone SVG**. Each row compares the same model in two fresh Docker containers. The left received the plain prompt. The right had Preview 2 installed and received the same prompt prefixed with `/ambition`.

![Three pairs of pelican illustrations. Left: baseline. Right: Ambition. Rows: DeepSeek V4.1 Flash, GPT-6.3 Astra and Claude Sonnet 5.5.](https://github.com/taliove/ambition-skills/releases/download/v0.1.0-preview.2/pelicans.png)

[Repository PNG](evals/preview-2/pelicans.png) · [Open the original SVG](evals/preview-2/pelicans.svg) · [View individual drawings](evals/preview-2/README.md#all-svg-attempts)

This is the entire third round, not a best-of selection. Sonnet wrote the bottom-right SVG before timing out. DeepSeek used the router without a recorded specialist call. Across all three prompt variants, **8/9 baseline runs and 5/9 Ambition runs** left a renderable SVG. These examples don't establish a visual winner.

**The difference was clearer on the bug fix.** All three models repaired the same CLI bug in both arms. Without Ambition, none left a regression test. With Ambition, all three left tests that independently failed on the old program and passed on the fix. Across the bug fix and a new `--count` flag, both arms passed 72/72 CLI checks. Summed run time rose from 248 to 379 seconds.

[All attempts, exact prompts and limitations](evals/preview-2/README.md) · [Paired run records](evals/preview-2/runs.json)

## One export, different requests

**Test the idea.** `/ambition Grill me on caching exports for finance.` Expect one question at a time, with a recommendation and its cost. [Grill](skills/ambition-discover/SKILL.md) normally finishes within three questions, never more than five. Clear tasks skip the interview.

**Write the brief.** Get one reusable prompt and an explanation. The quoted work stays untouched.

```text
/ambition-reframe Rewrite this request: “Make large report exports faster. Local changes only.”
```

**Build it.** Say who needs the result, what may change, what must stay the same, and what would count as failure.

```text
/ambition Let finance export the current filters. A retry must neither skip nor duplicate rows. Implement and test locally. Keep the API unchanged.
```

**Explore the behavior.** `/ambition Make an offline HTML explorer so I can interrupt an export and see which rows retry.` The page separates observations from simulations. For a visual diff, ask to compare the same retry on two versions. A read-only review creates no page.

**Learn the vocabulary.** `/ambition Teach me the one term behind this retry bug. Do not change code.` Expect one word with a source and a place to use it, not a lecture.

**Make a release decision.** A passing test on a different build says nothing about this package. Prior permission to edit does not carry over.

```text
/ambition Can we ship this package today? Review the evidence for this build only. No edits or deployment.
```

**Lift the acceptance bar, not the scope.** When fixing duplicate rows on retry, also check for missing rows. A typo-only edit stays a typo-only edit. No separate prompt rewrite is required.

After verified implementation, a light closeout stays silent unless something merits attention. Ask `/ambition Wrap up this completed task` for a deeper review with at most one question. [Paired cases](evals/OUTCOMES.md) distinguish stronger delegation from better results.

## Choose a skill

[**`/ambition`**](skills/ambition/SKILL.md) picks the first specialist by the outcome you ask for. If you already know where to start, call a specialist directly.

| When you need to… | Use | What to expect |
| --- | --- | --- |
| Calibrate Ambition for a project | [`/ambition-setup`](skills/ambition-setup/SKILL.md) | Project constraints, verification entry points and unknowns, without installing tools |
| Turn a rough idea into a prompt | [`/ambition-reframe`](skills/ambition-reframe/SKILL.md) | A copyable brief, without execution |
| Understand an unfamiliar system | [`/ambition-discover`](skills/ambition-discover/SKILL.md) | A traced path, assumptions, and open questions |
| Learn a domain's vocabulary, audit your own level, or get a learning report | [`/ambition-learn`](skills/ambition-learn/SKILL.md) | One next word with a source, a level estimate with evidence, and an opt-in learning ledger |
| Decide what to build first | [`/ambition-plan`](skills/ambition-plan/SKILL.md) | Testable slices, dependencies, and trade-offs |
| Fan out parallel workers for coverage, race candidates, run a critique gauntlet, or aggregate independent verification | [`/ambition-swarm`](skills/ambition-swarm/SKILL.md) | One evidence-backed report with per-slice results, ranked findings, and explicit gaps |
| Deliver a feature | [`/ambition-build`](skills/ambition-build/SKILL.md) | A working user path and regression evidence |
| Repair broken behavior | [`/ambition-fix`](skills/ambition-fix/SKILL.md) | A reproduction, a fix, and a regression test |
| Improve a UI layout or typography, or craft a visual or interactive deliverable | [`/ambition-design`](skills/ambition-design/SKILL.md) | An isolated prototype, a polished render, or a verified interaction, as requested |
| Audit a UI across web, iOS, iPadOS, Android phones and tablets, and desktop with personas, baselines, click logs and a before/after report | [`/ambition-audit-ui`](skills/ambition-audit-ui/SKILL.md) | A categorized, evidenced review index and before/after report with untested items called out |
| Establish or revise a versioned baseline for a taste dimension such as brand, interaction, motion, copy or accessibility | [`/ambition-baseline`](skills/ambition-baseline/SKILL.md) | A five-layer baseline with definition, spec, rationale markers, carry artifacts and revision history |
| Build, evaluate, calibrate or ship a recognition or prediction model from your own data, with baseline iterations, new data sources, grouped cross-validation, a frozen holdout and on-device budgets | [`/ambition-model`](skills/ambition-model/SKILL.md) | A testable modeling brief, frozen holdout, grouped validation evidence, an on-device budget report and a model package with untested items called out |
| Improve speed, cost, size, CI time, or agent workflow time | [`/ambition-optimize`](skills/ambition-optimize/SKILL.md) | Comparable measurements and a reason to keep or reject a change |
| Challenge a change or test suite independently | [`/ambition-verify`](skills/ambition-verify/SKILL.md) | Counterexamples and a verdict for each requirement |
| Decide whether to release | [`/ambition-deliver`](skills/ambition-deliver/SKILL.md) | A decision tied to a specific build, with gaps and rollback steps |
| Review recurring problems or triage a stale issue/PR backlog | [`/ambition-maintain`](skills/ambition-maintain/SKILL.md) | A one-off inspection or retrospective, not a recurring job |
| Wrap up completed work or audit AI-generated slop | [`/ambition-closeout`](skills/ambition-closeout/SKILL.md) | Read-only review of leftovers, redundant context and one reusable lesson; no automatic deletion or policy changes |
| Pause or resume work | [`/ambition-handoff`](skills/ambition-handoff/SKILL.md) | A portable handoff or a rechecked starting point |

## The Ambition protocol

Ambition uses the [Agent Skills format](https://agentskills.io/specification) for discovery. The **Ambition protocol** defines how the skills work together. You can use plain language; codes are optional.

| Rule | What it means in practice |
| --- | --- |
| Name the outcome | Identify the user, available evidence, hard limits, and a result that would count as failure. |
| Choose one owner | The router selects the next specialist. Parallel work has separate write scopes and one owner for integration. |
| Respect the exit | A request to investigate is not permission to fix. A release verdict is not permission to publish. |
| Show the evidence | Mark each requirement **pass**, **fail**, or **unverified**. Tie the observation to a version, input, and repeatable check. |
| Raise the ambition | Name the boldest defensible version within the user's limits — mechanism, estimate, cost — and keep it proposed unless authorized. The ambition level (L0–L3, default L3) sets how boldly execution work surfaces it and never lowers evidence standards. |
| Keep the protocol evolvable | The shared contract and index are the high-blast-radius core: change them only when at least two skills benefit and the full suite is re-checked. Do behavior-preserving refactors first; a guardrail breach is a one-vote veto judged by independent verification, and whole-suite fitness counts alongside the target metric. Keep an archive keyed by behavior descriptors and refresh cases when the model changes. |
| Open the cognition | In ordinary work, at most one closing lexicon line names the next term worth learning. An explicit learning request teaches one word at a time, keeps a user-level ledger and reports the curve with evidence. |

**Raise the bar for evidence, not the level of access.** The [shared contract](skills/ambition/references/contract.md) applies even when you invoke a specialist directly. Use the host's permission controls for hard limits; prompts are not a sandbox.

**Ambition follows understanding.** The more the agent knows about the user, this project and the domain, the more boldly it pursues the strongest defensible result. Each execution report ends with a ceiling line — the boldest defensible version, its mechanism, estimate, cost and status. [`/ambition-setup`](skills/ambition-setup/SKILL.md) records the ambition level (default L3), the directions that count as bold and the boundaries; [`/ambition`](skills/ambition/SKILL.md) reads the level, passes it to the specialist, and adjusts it from your reactions to proposals.

**Vocabulary opens the cognition.** When one term would unlock the user's next level, an execution report may end with one `Lexicon: <term> — <one sentence>` line; it never turns the task into a lesson. Explicit requests — teach me, interrogate my level, what did I learn — go to [`/ambition-learn`](skills/ambition-learn/SKILL.md), which keeps an opt-in user-level ledger and a per-domain curve, teaches one word at a time, cites the source of every term and produces an ambition learning report.

For repeatable workflows, `A` selects a responsibility and `P` specifies an action and stopping point. `A05 + P14` means check for regressions and show the evidence for each requirement. `P03` stops after the requirements interview; `P06` stops at cost review. Combining steps never overrides a review gate. See the [protocol index](skills/ambition/references/index.md) and [seven-step rebuild](skills/ambition/references/rebuild.md).

```text
/ambition A05 + P14 Check the export fix for regressions. Show evidence for each claim. Read only.
/ambition Pause here. Give me a handoff I can paste into a new session. Don't write a file.
```

When resuming, say whether to recheck progress or continue implementation. A handoff records past decisions; it doesn't renew permissions.

## Update or roll back

**Installed with npx?** Back up local changes and the lockfile first. To update the GitHub installation for this project:

```sh
npx skills update -p --source taliove/ambition-skills
```

For a **local checkout**, rerun the original `npx skills add` command with the checkout path instead. `update` does not refresh a local copy. To roll back, restore the matching skill files and lockfile together.

To **uninstall** from Claude Code, use the source recorded in `skills-lock.json` (the exact path for local installs):

```sh
npx skills remove taliove/ambition-skills -a claude-code
```

**Installed with the offline kit?**

1. Stop concurrent writes. Check the existing installation against its original kit. Back up only the directories you can attribute to that kit **outside** `.claude/skills/`, preserving local edits. Never move the entire `.claude/` directory.
2. Move those old skill directories out of the way, then install and check the new kit. The installer rejects conflicting files and redirected skill paths. If interrupted, inspect the partial installation before retrying; matching files can stay.
3. To uninstall, move out only the confirmed suite directories. To roll back, restore the backup, run `check` with the old kit, and start a fresh session.

## Contributing

For a workflow change, include the original request, the expected owner and stopping point, and evidence from a failing case and its corrected run. Redact private data. Keep both guides in sync and write skill instructions in English. Test installation in a disposable project, not a working team's checkout.

Edit [skills/](skills/) next to `kit.py`, never an installed copy. If files are missing, restore the checkout or unpack a fresh kit. For a new skill, update the [allowlist](kit.py), router, and evaluation cases together.

Start with a counterexample that fails. After an intentional skill edit, review the candidate digests against [SHA256SUMS](SHA256SUMS), update the manifest, then run the suite and build to a **new** path. The packer refuses to overwrite an existing file.

```sh
python3 -B pack.py --checksums
# Review and update SHA256SUMS before continuing.
python3 -B test_kit.py
python3 -B pack.py /tmp/ambition-team-new.zip
```

### Evaluate behavior

**Test `/ambition` on every release.** Run the fixed mixed-language, transcription, correction and clarification cases in fresh sessions on each model. Check actual dispatch, question count and stopping point. In the source checkout, `python3 -B evals/baseline.py start "$TAG" "$WORK"` freezes a round for the changed skills; `--all` runs every baseline and `--drawing` adds the visual round. With evidence collected, use `render "$WORK"` to refresh both guides, then `check "$TAG"` to verify them. See `evals/BASELINE.md` in the source repository. Improved or unchanged means same-round visual requirements, not aesthetic rank.

[Routing cases](evals/routes.md) check the first specialist and stopping point. They don't prove execution.

**Pelican: draw once per round, share across models.** Run `python3 -I evals/pelican.py` and save the JSON. It randomizes the item in the bill and the bicycle decoration without calling models. Use four fixed models labeled A–D. Keep the mapping in the private run directory only. Give each model `prompts.off` and `prompts.on` (eight runs). Only the `/ambition ` prefix differs. Reuse the saved prompts for retries; draw again next round. Replay with the same generator version and seed, e.g. `--seed 42`. Check both details visually as well as rendering the SVG.

For each [behavior case](evals/evals.json), run at least one pair of fresh sessions:

- **Compare like with like.** Send the original `prompt` in a clean project without Ambition. In another clean project, install and check the candidate, then prefix the same prompt with `/ambition `. Match host, model, permissions, and budget. Exclude personal skill conflicts and keep the rubric and previous answers out of both sessions.
- **Replay interviews.** If `replies` are provided, send one per turn only after a question. Count individual questions across skills, not messages. Keep the final response.
- **Collect evidence.** Resolve `files` relative to `evals/`. For every case with files, copy `fixture/` into each fresh project and run from that copy. Never carry a fix into a later case. After setup and before prompting, record each project's file list and hashes. Compare additions, edits, and deletions afterward. Keep transcripts, tool records, and command output outside both projects.
- **Isolate each pair.** In Docker, start a fresh non-root container per arm with the same image digest, CPU, memory and time limits. Never mount the host home or Docker socket. Keep credentials out of the project. Provide a browser for prototypes and interactive explainers. Verify the first `owner` against actual skill invocations or file reads in the suite arm only. Report routing separately from task outcomes; a correct answer alone does not prove a skill ran.
- **Score each run.** Record the case, kit version, host, and model. `expected_output` is a summary. Mark every assertion **pass**, **fail**, or **unverified**, with evidence. Only all-pass counts. Each repair run needs its own failing test before the fix and passing test afterward; the other session is not its before-state.

## License

[MIT + NO ANTHROPIC (MITNA-1.0)](LICENSE) is a source-available license, not standard MIT or an OSI-approved open-source license. We use the [Token-Spark text](https://github.com/Token-Spark/mitna/blob/9add0fc203d2ca4a706b36efded06c577fea5f14/LICENSE). Section 2 excludes Anthropic and specified related parties. Section 2(c) preserves independent users' choice of tools for their own non-Anthropic purposes. Keep the notice and exclusions with copies and redistributions. The full license controls.
