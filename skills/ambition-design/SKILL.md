---
name: ambition-design
description: Review or improve interfaces, compare isolated prototypes, reduce friction, and verify accessibility or cross-device behavior. Change the production UI only with a chosen direction and explicit authorization.
---

# Let the same user finish the same task

Read the [shared contract](../ambition/references/contract.md) first. Read the project's visual guidelines, existing tokens, and components, and identify the task's starting point and real endpoint. Hold the viewport, theme, data, and state fixed, walk the flow before changes, and record steps, error-recovery cost, first feedback, and time to actual completion.

1. For review only, leave everything as is. When exploring, first write the observation that would disprove the hypothesis, the time box, and discard criteria. Use redacted data in an isolated prototype to compare two mutually exclusive flows; to compare layouts, use three low-cost interactive alternatives. Record backtracking, mistakes, and recovery. Keep measured conclusions separate from aesthetic preferences; stop at a recommendation and open options. Demo data does not mean the backend works, and a prototype is not automatically merged into production.
2. When a direction is chosen and implementation is authorized, remove unnecessary steps while keeping required confirmations and permission checks. Give clear feedback for loading, empty, failure, success, duplicate triggers, and retries. Distinguish a request being accepted from the operation succeeding. Handle focus order, keyboard back navigation, readable labels, contrast, overflow, and reduced-motion preference.
3. On a real device or real browser, replay the key task and failure recovery with the same input. For web, capture and actually inspect all four combinations: desktop/narrow × light/dark. For native, verify on supported platforms and sizes. Complete the keyboard path independently. Latency requirements follow the [measurement criteria](../ambition-optimize/SKILL.md), separating first visible feedback from usable results. Rerun under the same conditions after fixes.
4. Deliver same-state before/after comparisons, observations, and untested items. Without a browser, report the blocked combinations; do not substitute code reading or diagrams. Do not claim higher user satisfaction without observing real users.
