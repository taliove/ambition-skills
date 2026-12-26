# Baseline: freeze the state before you judge it

A baseline is the frozen state of a product and its environment before any change, so that every observation can be replayed and every fix can be compared under identical conditions. Create one before the first audit step and reuse its ID everywhere: observations, click logs, review index entries and the final report.

## What to freeze

- **Baseline ID and time.** Use a readable ID such as `BL-2026-12-27-web-chrome-1280` or `BL-2026-12-27-ipad-stage-manager`. One baseline covers one environment.
- **Build and version.** Commit SHA, build number, app version, web deploy identifier, or local URL plus how it was started.
- **Environment.** OS and version, browser and version, device model, simulator or emulator image, display scale (DPR), viewport or window size, orientation, theme (light or dark), locale, text size (default, large, 200%), reduced-motion setting, high-contrast setting, input method (touch, pointer, keyboard, stylus).
- **Data and account state.** Seed data, fixture, login and permission state, subscription or plan, network condition (normal, slow, offline). Never use real user data; redact samples.
- **Task scripts.** The exact steps each persona will run, written before the run so they cannot be adapted to what the product happens to do.
- **Captures and measurements.** Screenshots or screen recordings at the start and after each state change, the click log for the run, and timings: time to first visible feedback, time to usable result, time to complete the task, number of steps, recovery time after an error.

## Store and replay

- Keep each baseline in its own directory, for example `audit/baselines/<id>/`, with `state.json`, `screens/`, `log.jsonl` and `timings.json`. Treat it as immutable: a rerun writes a new file, never edits the old one.
- After a change, rerun the same task script with the same environment, data and state. Compare step by step: expected, observed, screenshot, timing.
- Change one variable at a time. If a fix changes layout, do not also change the viewport or theme.
- A step that cannot complete, a missing state, a visual mismatch, or a blocked combination is a finding with the baseline ID attached.

## What proves failure

- The task cannot be finished, or needs a step the script did not require.
- A control is unreachable, invisible, covered by chrome or safe area, or has no feedback.
- The same input produces different results between the baseline and the candidate, or between two devices that should behave the same.
- A state (loading, empty, error, disabled, duplicate submit, recovery) is missing or leaves the screen stuck.

## Report the gaps

List every blocked combination (no simulator image, no remote device, no browser, no screen reader) with the reason and the smallest next action to unblock it. Do not substitute code reading, a diagram, or a screenshot from another platform for a run you could not perform.
