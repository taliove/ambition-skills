# Click log: record every control and every step so it can be replayed

The click log is the evidence spine of the audit. Enumerate the controls, walk them, and write one row per step. A control that was never clicked is an untested item, not a pass.

## 1. Inventory the controls

For each screen and state, list every interactive element from the DOM or accessibility tree: buttons, links, inputs, toggles, tabs, menus, pickers, gestures, drag handles, disclosure controls. Save the inventory per baseline ID. Group controls by flow so the walk can follow a task from start to finish.

## 2. Walk every flow and state

- Click every control in the inventory at least once per platform slice. Follow every flow end to end, including the failure path and the retry.
- Cover these states for each flow: loading, empty, error, success, disabled, duplicate submit, cancel and back, permission denied, offline or slow network, long text, large text, RTL.
- Check the keyboard path and focus order independently of the pointer path.
- On tablets, also exercise split view, Stage Manager, orientation change, pointer or trackpad, external keyboard and stylus.
- When a state change happens, capture a screenshot before and after. Measure time to first visible feedback and time to usable result separately.

## 3. Row format

Write one JSONL row (or the same columns in a table) per step. Keep the fields stable so runs can be compared and replayed:

| Field | Meaning |
| --- | --- |
| `step` | Sequential number within the run |
| `timestamp` | ISO 8601 time of the action |
| `baseline_id` | The frozen baseline this run belongs to |
| `persona` | Persona running the script |
| `platform` | web, ios, ipados, android, android-tablet, windows, macos, tv, spatial |
| `device` | Device model, viewport or window size, orientation, DPR |
| `screen` | Screen or route where the step happened |
| `target` | Semantic selector, accessibility id, label or visible text |
| `action` | tap, click, type, swipe, key, hover, drag, back |
| `expected` | What should happen, written before the action |
| `observed` | What actually happened |
| `result` | pass, fail, blocked |
| `screenshot` | Path to the before or after capture |
| `latency_ms` | Time to first feedback or to the result, whichever is recorded |
| `note` | Anything that explains the step |

## 4. Replay and compare

- Store the log with the baseline: `audit/baselines/<id>/log.jsonl`, screenshots beside it. Never edit a finished run; a rerun writes a new file.
- After a fix, replay the same task script under the same conditions and diff the two logs step by step. A fixed finding shows the same step passing; a regression shows a previously passing step failing.
- Replay must not depend on memory or a summary. If a step cannot be replayed from the recorded target and action, the log is incomplete.
- Report coverage as controls clicked out of controls inventoried, and flows completed out of flows planned, per platform slice. Any gap goes to the review index as an untested item.
