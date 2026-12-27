# Cross-perspective evidence gate

Run this gate twice: after the brief, and after evaluation and the on-device gate. Each lens is an evidence standard, not a costume.

## Lenses

- **Domain expert:** Are labels, taxonomy and metric right for the field? Is the test set representative?
- **End user:** Is the output understandable without jargon? What happens when the model is unsure?
- **ML reviewer:** Leakage, significance, baseline strength, metric gaming, holdout discipline.
- **On-device engineer:** Size, cold and warm latency, memory, energy, quantization drop, untested devices.
- **Privacy and compliance:** Consent, data minimization, on-device versus cloud, retention, personal data, license.
- **Red team:** Holdout reuse, seed cherry-picking, threshold tuned on the holdout, duplicate rows, a counterexample that breaks the claim.

## How to run it

- Use a fresh reviewer, as a subagent when available, that does not see the author's conclusion. Give it the evidence, the rubric and the claim to challenge; blind it to the expected answer.
- If no subagent is available, take each lens in turn yourself and record the observations separately.
- Do not let the author approve the author's output. LLM reviewers can hallucinate and prefer their own output; prefer a different context or model, and keep human judgment for conflicts.
- Every finding needs a reproducible artifact (file, command, line, measurement) and a cited principle; drop findings without both and record the drop.
- Separate factual checks (numbers, leakage, sizes) from judgment calls, and label which is which.

## Output

- Accepted findings with severity and confidence.
- Conflicts left as open items with their owners; do not force agreement.
- Untested items and whatever the evidence does not cover.
- A verdict against the acceptance thresholds; a failed gate blocks delivery.
