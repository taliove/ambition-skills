---
name: ambition-design
description: Review or improve a UI, compare isolated prototypes, test accessibility across devices, craft polished visual, motion or interactive deliverables, or render an existing evidence trace as an interactive explainer.
---

# Let the same user finish the same task

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task.

Read the [shared contract](../ambition/references/contract.md) and project visual guidelines. Reuse existing tokens and components.

**Visual craft:** For rendered, animated or interactive work, aim for the quality a practitioner would respect. Study references of the real thing first, then get a rough version working end to end. Spend most of the time looking at the output: render it, zoom in, compare it with the references, check back-to-back frames for flicker or strange motion, and play an interaction like a real user. Judge small details such as background elements, not only the main subject. Fix the worst problem and look again; if something still looks off after a few tweaks, rebuild it. Treat the first complete version as a draft: have a fresh reviewer or subagent critique the frames like a picky expert, then take another full pass. Use quick previews while working and leave time for a sharp final render. Report what still looks weak and what you could not check. When the user is unavailable, make the creative calls yourself and state the assumptions.

**Explicitly requested interactive explainer or review page:** Ground it in a source trace or matched comparison. Build one isolated offline HTML artifact, not competing prototypes. Let the reader change an input or switch versions, see what changed and trace why to source. Label observations, simulation assumptions and unknowns separately. Verify controls and outputs using steps 3–4, then stop. Leave the product untouched.

For product UI work, replay the task before changes. Hold viewport, theme, data and state fixed. Record steps, recovery cost, first feedback and time to actual completion.

1. For review only, leave everything as is. When exploring, first write the observation that would disprove the hypothesis, the time box, and discard criteria. Use redacted data in an isolated prototype to compare two mutually exclusive flows; to compare layouts, use three low-cost interactive alternatives. Record backtracking, mistakes, and recovery. Keep measured conclusions separate from aesthetic preferences; stop at a recommendation and open options. Demo data does not mean the backend works, and a prototype is not automatically merged into production.
2. When a direction is chosen and implementation is authorized, remove unnecessary steps while keeping required confirmations and permission checks. Give clear feedback for loading, empty, failure, success, duplicate triggers, and retries. Distinguish a request being accepted from the operation succeeding. Handle focus order, keyboard back navigation, readable labels, contrast, overflow, and reduced-motion preference.
3. On a real device or real browser, replay the key task and failure recovery with the same input. For web, capture and actually inspect all four combinations: desktop/narrow × light/dark. For native, verify on supported platforms and sizes. Complete the keyboard path independently. Latency requirements follow the [measurement criteria](../ambition-optimize/SKILL.md), separating first visible feedback from usable results. Rerun under the same conditions after fixes.
4. Deliver same-state before/after comparisons, observations, and untested items. Without a browser, report the blocked combinations; do not substitute code reading or diagrams. Do not claim higher user satisfaction without observing real users.
