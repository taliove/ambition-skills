---
name: ambition-discover
description: Explore an unfamiliar codebase read-only, trace a business flow, interview the user about requirements, challenge assumptions, or prepare a minimal context pack.
---

# Start from one real input

Read the [shared contract](../ambition/references/contract.md) first. Stop after explaining what you found. Do not implement changes.

1. For an interview, use the supplied material to identify who is blocked, in what situation, and what success would change. Remove the proposed approach and write an opposing explanation, a distinguishing observation, non-goals, and acceptance examples. Order questions by their impact on decisions and ask only the first question whose answer changes the plan.
2. When taking over or investigating, follow one real input, or one explicitly marked as synthetic, from entry through state, storage, return, and failure recovery. For each key transition, give the path and symbol or a repeatable observation. Find one counterexample where the path fails. Check disagreements against the narrowest authorized sources, labeling source, time, fact, and inference. Without a repository, report the missing evidence; do not invent a directory structure.
3. When asked to challenge a proposal, give the strongest counterargument, two alternative routes with different mechanisms, and the evidence that would change the recommendation. When asked for a system map, let the reader jump from one user path to source code, boundaries, dependencies, deployment points, and failure propagation sites; mark edges that cannot be proven as unknown.
4. Deliver an answer a person can use: goals and failure examples, key evidence, open decisions, and the smallest next step. When taking over, attach a one-page index of essential sources, each item stating what question it answers; if context can be isolated, have a fresh session restate the goal and failure conditions from the material alone and record deviations; otherwise mark it unverified.
