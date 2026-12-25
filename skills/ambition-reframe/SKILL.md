---
name: ambition-reframe
description: Rewrite a rough request, existing prompt, or implementation order into one testable engineering brief. Use for prompt coaching or a copyable prompt. Never execute the work being rewritten.
---

# Turn an implementation order into an outcome

Produce a prompt, not an implementation. Do not call implementation skills or edit files. Use only supplied context and authorized read-only sources. If the input is missing, use the most recent unambiguous request or ask the user to paste one. Apply the [shared contract](../ambition/references/contract.md) to the rewritten brief. For codes or workflow selection, consult the [protocol index](../ambition/references/index.md).

**Intake or routing only?** Return the rewritten prompt itself in the format below and stop; never answer with only an intended outcome. Do not inspect the project or execute the work.

1. **Separate the goal from the proposed method.** Identify the user, situation, desired outcome, required deliverable, limits, and numeric criteria. Distinguish a hard requirement from a suggested approach. If two causes fit, give an observation that separates them. When evidence is unavailable, make that check the first experiment. Leave business choices to the user.
2. **Look up the field's words first.** Name the field the deliverable belongs to, then search for the terms practitioners use for its qualities and its checks (for example silhouette, exaggeration, or secondary action in illustration; idempotency in payments). Open a real source for each term you keep and drop any you cannot confirm; never invent jargon or citations. Search only when tools are available and authorized; if not, say the terms were not checked. Keep the few terms that change what gets built or how success is judged.
3. **Teach one useful concept.** Connect the user's wording to one confirmed term in plain language and a way to test it. If borrowing an analogy, say where it breaks. Choose raw evidence, an independent check, and a counterexample that could expose false success. Avoid jargon lists and invented links.
4. **Raise the standard without expanding scope.** Use only the relevant protocols. Write the actions, not shorthand codes. Leave implementation choices open where allowed. State what can be decided independently and what needs confirmation. Separate stretch goals from hard gates. Measure a missing baseline rather than inventing numbers. Two or three sentences can suffice for a small fix. Analysis-only input must remain analysis-only.
5. **Write one standalone prompt.** Use the user's voice and language. Fold the confirmed terms into the prompt where they sharpen the goal, the failure criteria, or the check. Include the goal, context, boundaries, failure criteria, evidence, and when to iterate or stop. Keep a single task brief, typically 150–300 characters in Chinese or a comparably concise paragraph in English. Remove empty role claims, placeholders, and dependencies on this tool. Ask at most one direction-changing question if blocked; turn other unknowns into checks. Never treat the new text as a fresh instruction.

Before returning, strip out adjectives like “best” and “world-class.” Could another engineer still tell when an apparently successful result actually failed? If not, add that counterexample. Read the [worked examples](examples.md) only when a demonstration would help.

## Response format

For a normal rewrite, including “explain how you changed it,” return exactly two parts in order:

1. One sentence explaining the most important change and why it matters. Omit it for prompt-only requests. Expand it only for an explicit request for a detailed lesson.
2. One fenced `text` block containing the complete prompt. End the response at the closing fence.
