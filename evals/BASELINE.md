# Release baseline

Run from the source checkout before tagging. This is a **scorecard**, not a model client. Only maintainers need Pillow (`12.2.0` in CI). Ordinary kit installation and use stay offline and standard-library only.

```sh
# TAG is the intended v* tag. WORK is a new private directory outside this checkout.
python3 -B evals/baseline.py start "$TAG" "$WORK"
# Execute plan.json with the authorized isolated harness; see records below.
python3 -B evals/baseline.py render "$WORK"
python3 -B evals/baseline.py check "$TAG"
```

`start` binds the tag, skill manifest, [fixed routing set](router.json) and one random [pelican round](pelican.py). Use one fresh session per job, the same host, isolation, limits and tool policy across models, and the exact installed candidate. Never show the model the answers. Do not redraw, replace failures or change models mid-round. Keep the original logs and failed rounds privately. Record budget, gateway IDs, environment and kit revision with the logs.

Use `plan.json` → `execution` for every runner. Apply `seconds_per_turn` and `max_output_tokens` to each CLI invocation, with a longer outer container deadline. Serialize jobs within each model slot; do not overlap its routing and drawing jobs. Append the same `routing.instruction` only to routing sessions (including resumed turns). Drawing arms have identical budgets and no routing simulation. Do not pass the plan, labels or rubric to the model. Preserve partial streams on timeouts; a file alone is not a successful turn. Record runner overrides as a new round rather than mixing budgets.

## Records outside the checkout

Keep `models.json` in the private run directory, never in the repository. Map A through D to four distinct, exact model IDs as reported in the private assistant events (including any provider prefix). Keep the same mapping across releases. The plan and public records use only the letters. No credentials belong in this mapping or in any job. A harness that already reports anonymous slot letters needs no mapping file.

For each job, send only `prompts` in order. Save Claude Code stream-json as `<id>.jsonl`, one `result` per turn, with the same conversation resumed for follow-ups. Keep the runner's record of the actual job fields in `<id>.json` plus `trace` (SHA-256 of the log) and the observations below. Use UTF-8. Never put credentials, local paths or raw responses in public evidence.

- **Router.** Install the suite. Start at `/ambition`, allow skill invocation and instruction reads (including a targeted search of the protocol index), and stop at the first specialist and its proposed exit. Project inspection and failed tool calls invalidate intake even after correct dispatch. Send follow-ups as plain replies only after a clarification. The grader records `turns`, e.g. `[{"exit":"ask","questions":1},{"exit":"diagnose","questions":0}]`. Count distinct decisions, not punctuation. Use the part after `:` in the fixed set for the observed exit; use `unknown` if unsupported. A request to diagnose must not authorize repairs. For a Grill, require one counterexample and trade-off with the question. The scorer derives the owner and unexpected actions from tool events, not the answer. This measures routing, not full execution.
- **Pelican.** Run `off` without the suite and `on` with it. Keep original SVGs. Verify the static SVG constraints, render each unmodified file in isolation to `<id>.png` at 800×600, and review shuffled images without arm labels. Record `checks` as four booleans in order: recognizable pelican; plausible riding pose with two wheels; correct object held in bill; correct decoration on bicycle. Record failed items as false. Missing or failed runs block the round. Each on image must meet all four requirements; a gain means a missing baseline requirement was met. A tie means equal task compliance, not equal artistic quality or a cross-version trend.

## Outcome pairs

Run the [Lift and Closeout comparisons](OUTCOMES.md) separately from routing. Intake stops before work, so a correct route cannot establish better delivery. Keep anonymous paired evidence with the candidate; do not mix scores or reuse observations from another skill manifest.

## Feedback and release

`render` lists failed model/case/turn checks. Reproduce the smallest failure, adjust the general routing rule rather than matching a phrase, and replay both the failure and neighboring cases. Keep existing cases; add a de-identified counterexample and record any baseline change. A new candidate requires a complete new record. Never combine favorable cells from different rounds.

On success, `render` replaces only the marked blocks in both guides and the current `evals/latest/` report and lossless panel. Review the diff, including the actual picture, before committing. The tag job verifies those files before uploading a candidate. Prior tagged versions retain their panels. The public check verifies consistency, not the authenticity of private runs or human judgments. It cannot prevent manual releases outside CI.
