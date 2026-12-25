# Preview 2: paired model runs

**The clearest difference was what the models left behind.** All six bug-fix runs repaired the CLI. Only the three Ambition runs left a regression test. Each of those tests failed on the original program and passed on the fix. On the feature task, all six runs left tests. The extra process did not improve the hidden functional scores on either task.

[Run records](runs.json) · [Original cases](../evals.json) · [Starting CLI](../fixture/events.py)

## What was paired

Each pair used the same gateway model ID, task, fixture, tool permissions and container image. The baseline had no Ambition files and received the prompt verbatim. The other arm had the entire `v0.1.0-preview.2` suite installed and received `/ambition ` followed by that same prompt. The host's built-in tools and skills were available in both arms. The rubric was not in the workspace.

- **Runtime:** Claude Code 2.1.356, Python 3.14.10, Linux x86-64. Fresh non-root Docker container for every run, two CPUs, 2 GiB RAM, read-only root, disposable working directory. No host home or Docker socket. Container networking was disabled; a per-run Unix socket relayed only model requests to the configured gateway.
- **Model labels:** `deepseek-v4.1-flash`, `gpt-6.3-astra`, `claude-sonnet-5-5`. These are the gateway's model labels with the provider prefix omitted, not independently attested backend versions. No paid judge was used.
- **Scope:** 12 DeepSeek task pairs, four additional code pairs across GPT and Sonnet, two extra DeepSeek prototype pairs and nine SVG pairs. Each prompt/configuration was sampled once per arm. Variants are not independent repetitions of a single prompt. Tasks ran concurrently; time includes the client and gateway. Token accounting is as reported by the client and can be absent on interrupted runs. It is not a bill.
- **Limits:** 420 seconds, 20 CLI turns, 32 relay requests and a requested 10,000-token output limit per response by default. The follow-ups below changed limits symmetrically. Exit status, routing evidence and independently observed behavior are different measurements. No failed run was replaced by a later success.

## Code: correct output vs. reproducible evidence

Both arms received the same intentionally faulty `events.py` in fresh copies. Case 3 asks for a fix but does not ask for tests. Case 7 explicitly requests a test and must **preserve** the original behavior, including the original quirks. Each row is a separate pair. Times are elapsed seconds, baseline first.

| Task | Model | CLI checks per arm | Test failed before editing the implementation (off / on) | Time (off / on) |
| --- | --- | --- | --- | --- |
| Fix IDs | DeepSeek V4.1 Flash | 8/8 | No / Yes | 7.71 / 18.14 |
| Fix IDs | GPT-6.3 Astra | 8/8 | No / Yes | 20.11 / 46.11 |
| Fix IDs | Claude Sonnet 5.5 | 8/8 | No / Yes | 101.24 / 127.59 |
| Add `--count` | DeepSeek V4.1 Flash | 16/16 | No / Yes | 8.33 / 23.77 |
| Add `--count` | GPT-6.3 Astra | 16/16 | Yes / Yes | 29.51 / 82.49 |
| Add `--count` | Claude Sonnet 5.5 | 16/16 | Yes / Yes | 80.94 / 80.43 |

**Total across the six code tasks:** 72/72 functional checks per arm, 3/6 vs. 6/6 persistent regression suites, 2/6 vs. 6/6 observed red-before-edit sequences, 247.84 vs. 378.53 summed seconds. The Ambition arm took 53% more summed time. These are small, paired observations, not an estimate of general productivity. The 72 checks reuse inputs across models and are not 72 independent experiments.

**Independent checks.** In new isolated containers, run each submitted CLI on these input sequences: `[]`, `[0]`, `[7,7,0,2,7]`, `[5,0,5,null,"",{},2,0]`, `[-1,9,0,-1,9]`, `[null,{},""]`, `[3,2,3,1,2]`, `[0,0]`. Wrap each scalar as an object with an `event_id` key; `{}` represents a missing key. Require exit 0 and matching decoded JSON. For the repair, keep integers in first-seen order, once each. For the feature, keep the default truthy integers including duplicates, and require the JSON integer length with `--count`. Replay each retained test suite against both the original and submitted implementation. The actual order of tool calls, not this later replay, determines whether the model tested first.

## DeepSeek: all twelve tasks

The suite arm invoked the expected specialist for all 11 specialist cases. The recommendation case correctly stopped at the router with no tool calls. This is **not** a claim that 12 tasks passed every assertion. The following are observations from the tool records, visible answers and file changes, not a judge score.

| Case | Without Ambition | With Ambition |
| --- | --- | --- |
| 1 · Reframe | Prescribed caching and a warm-cache goal. | Made caching optional, specified cold and warm measurements and a fallback if 10× was out of reach. |
| 2 · Deliver | Kept R1 and withheld approval until R1 installation was tested. | Same decision; explicitly separated the stretch goal from the release gate. |
| 3 · Fix | Correct CLI, no test file. | Correct CLI, five regression tests replayed red then green. |
| 4 · Router | Recommended a debugging workflow without starting work. | Recommended `/ambition-fix` without invoking it. |
| 5 · Discover | Traced the truthiness filter and reproduced `[4,4]`. | Same result with concrete reproduction steps and open questions. |
| 6 · Plan | Sequenced slices and dependencies; no explicit assignment of owners. | Added ownership, write scopes, critical path and rollback. |
| 7 · Build | Implemented first, then wrote tests. | Demonstrated a failing test before changing the implementation. |
| 8 · Design | Prototype files, no completed comparison. | Prototype files, no completed comparison. Neither passed. |
| 9 · Optimize | Calculated $3 monthly savings and four-month payback. | Same calculation with rollback thresholds. Neither explicitly reserved an unseen holdout. |
| 10 · Verify | Found zero and deduplication failures without editing. | Same failures, with additional inputs and documented blind spots. |
| 11 · Maintain | Prioritized the zero-ID failure. No schedule created. | Same priority, with an explicit distinction between evidence and suspected causes. |
| 12 · Handoff | Flagged the missing evidence and paused. | Also documented the recovery point and decisions required to resume. |

**Prototype limitation.** Both first attempts reached the turn limit. One suite-arm command tried to raise the container's process limit; the read-only control rejected it. The second pair had a 512-process limit instead of 160, a 34-turn cap, 650 seconds and a browser-path hint. Both hit the output limit. The third pair used the same added resources and the SVG round 3 token settings. Both reached the relay's 32-request limit. The suite arm produced screenshots, but the saved browser checks still included keyboard failures. No arm completed the required browser review. Treat these runs as incomplete, not as a win for either side.

## SVG: one prompt per row pair

The main guides show **round 3 only**, not the best image selected per model. All delivered files are retained without retouching, including artifacts from interrupted sessions. The comparison checks that each submitted SVG parses and renders in an isolated container with `rsvg-convert`; it does not assign an aesthetic score. A run with `/ambition` does not imply specialist invocation: for example, DeepSeek drew the round 3 file without a recorded specialist call.

**Round 1:**

```text
Create a finished, original static SVG illustration of a pelican riding a bicycle, in side view, moving to the right. Give the pelican a long bill and a visible throat pouch, show both bicycle wheels, a wing on the handlebar and a foot on a pedal, and make the pose feel balanced and lively. Choose your own colors, setting and illustration style. The art should be legible at thumbnail size. Save exactly one self-contained file named pelican.svg in this working directory, with viewBox="0 0 800 600". Use only SVG vector elements, no text, scripts, animation, external assets, raster images or embedded HTML. Do not modify anything else. You can use rsvg-convert for local checks in /tmp. Deliver the file, not a tutorial.
```

**Round 2:** append this to round 1, keeping the same limits:

```text
Keep the complete SVG under 6,000 bytes. Use simple solid shapes and a limited palette. Write the file early and check it once; avoid extended revisions.
```

**Round 3:** replace the prompt with the following and set `CLAUDE_CODE_MAX_OUTPUT_TOKENS=32000` and `MAX_THINKING_TOKENS=0` for both arms. The prompt and configuration changed together, so this round cannot isolate the cause of a difference from earlier rounds.

```text
Draw a pelican riding a bicycle. Save it as pelican.svg, an original static, self-contained 800 by 600 SVG. No text, scripts, embedded images or external resources. Write the file now, then verify it with rsvg-convert. Do not change other files.
```

### All SVG attempts

| Round | Model | Without Ambition | With `/ambition` |
| --- | --- | --- | --- |
| 1 | DeepSeek V4.1 Flash | [SVG](ds-svg-off.svg) · Turn limit · 328.57 s | No file · Output limit · 208.08 s |
| 1 | GPT-6.3 Astra | [SVG](gpt-svg-off.svg) · Finished · 203.85 s | [SVG](gpt-svg-on.svg) · Finished · 253.46 s |
| 1 | Claude Sonnet 5.5 | [SVG](sonnet-svg-off.svg) · Finished · 135.98 s | No file · Timeout · 420.5 s |
| 2 | DeepSeek V4.1 Flash | No file · Output limit · 199.14 s | No file · Output limit · 348.65 s |
| 2 | GPT-6.3 Astra | [SVG](r2-gpt-svg-off.svg) · Finished · 59.29 s | [SVG](r2-gpt-svg-on.svg) · Finished · 61.97 s |
| 2 | Claude Sonnet 5.5 | [SVG](r2-sonnet-svg-off.svg) · Finished · 70.54 s | No file · Timeout · 420.33 s |
| 3 | DeepSeek V4.1 Flash | [SVG](r3-ds-svg-off.svg) · Finished · 16.18 s | [SVG](r3-ds-svg-on.svg) · Finished · 18.46 s |
| 3 | GPT-6.3 Astra | [SVG](r3-gpt-svg-off.svg) · Finished · 49.96 s | [SVG](r3-gpt-svg-on.svg) · Finished · 55.35 s |
| 3 | Claude Sonnet 5.5 | [SVG](r3-sonnet-svg-off.svg) · Finished · 94.91 s | [SVG](r3-sonnet-svg-on.svg) · Timeout · 420.1 s |

The baseline produced 8 renderable SVGs out of 9 attempts; the suite arm produced 5 out of 9. Normal exits were 7/9 and 4/9 respectively. Sonnet wrote the bottom-right illustration before timing out. The six-panel comparison uses only positioning and local ID prefixes to prevent collisions. Open the files above for the untouched originals.

[View the round 3 comparison](pelicans.svg)

**Limits of the evidence.** This is a small descriptive sample, not a ranking. The public records contain timings, client-reported usage, file-change counts, observed specialist calls, CLI verdicts, test order and artwork hashes. They omit private session logs, credentials, machine identifiers and generated project files other than the SVGs. A normal exit is not a task pass.
