# Brief: understand the need, then rewrite it as a testable modeling brief

## Do not assume the user's level

The same words can come from a beginner, a practitioner or a top expert. Do not label the user; adjust as replies arrive.

- Pair every technical choice as: plain-language outcome, expert term in brackets, cost, and one recommended default.
- Never require the user to pick between unnamed algorithms. Offer two or three concrete outcomes such as "every answer is certain, or the app says it is unsure".
- A beginner chooses outcomes; an expert may name methods. Accept either; never make a beginner pass a vocabulary test.
- Put the plain-language conclusion first in every reply and in the final model card. Keep the terms as an appendix.

## Ask at most three decision-changing questions

Share the [Grill](../../ambition-discover/SKILL.md) budget: three normally, five total across the task.

Ask only what changes the brief. Typical first questions:

1. What visible decision does the app make from the model's answer, and what happens when the answer is wrong?
2. What does "works well" look like in a real failure example, and what would count as good enough first?
3. Where does it run (on device or cloud), and what data or privacy limits apply?

Do not ask for model names. Turn missing numbers into checks rather than inventing them.

## Look up the field's words first

Use the [reframe](../../ambition-reframe/SKILL.md) method: name the task family, search for the terms practitioners use for its qualities and its checks, open a real source for each term kept, and drop what cannot be confirmed. With no search access, say the terms were not checked.

Candidate mappings to verify and trim to those that change acceptance:

| User phrasing | Candidate terms to confirm |
| --- | --- |
| "recognizes well" | per-class precision and recall, macro vs micro F1, mAP, class imbalance, confidence calibration (ECE) |
| "does not generalize" | distribution shift, domain generalization, group cross-validation, worst-group accuracy |
| "more data sources" | source, site, device and time grouping, leave-one-source-out, duplicate and near-duplicate leakage |
| "embed in the app" | on-device inference, quantization, model size, cold and warm latency, peak memory |
| "recipe recognition" | fine-grained classification, hierarchical labels, multimodal fusion, input resolution |

## The modeling brief

Write one testable brief in the user's language and level. Fields:

- Task type and the visible decision it feeds.
- Inputs, outputs and label definition; who produced labels and how.
- Primary metric and the acceptance threshold; hard guardrails (latency, size, privacy).
- One concrete failure example and one counterexample that would expose false success.
- Known data sources and missing ones; group or time keys; deployment target.
- Non-goals, stop conditions and open decisions.

## Ambition ceiling (A20)

After the brief, state in one line the boldest defensible version beyond the immediate ask: mechanism, estimate, cost, smallest validation experiment and status (proposed or confirmed). Keep it proposed unless the user's authorization covers it.
