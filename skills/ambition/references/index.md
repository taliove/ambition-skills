# Protocol index

**A** codes assign engineering responsibilities. **P** codes specify a step and where it ends. Accept `A1`, `P03`, or `A05 + P14`; leading zeros are optional. Keep the letters distinct. Ask which series a bare number belongs to if ambiguous. An unlisted code has no owner. Stop at the router and ask for the intended code alone, even if the topic suggests a specialist. If given only a code, explain its purpose and ask what to apply it to.

Find `ambition-` plus the owner in the third column via the [router's links](../SKILL.md), without restarting the router. For an explicit code, **perform only the work in that row**. Borrow the specialist's method without expanding the deliverable. For a rewrite, extract the method without executing it.

| Code | Task | Owner | Action and exit |
| --- | --- | --- | --- |
| A01 | Autonomous engineering | build | Work backward from the outcome. Complete and verify authorized, reversible slices. |
| A02 | Cloud collaboration | plan | Define dependencies, exclusive write scopes, and integration checks. Dispatch only with execution approval. Fall back to local work if cloud execution is unavailable. |
| A03 | Autonomous troubleshooting | fix | Read logs, try a different testable approach, then ask with evidence only if blocked. |
| A04 | Self-verification | verify | Build the shortest repeatable check that fails on the broken version and passes on the correct one. |
| A05 | Zero regressions | verify | Record known failures and expected behaviors. Compare identical inputs before and after. |
| A06 | Flaky tests | fix | Replay ordering, timing, and contention. Report failure distributions before and after. |
| A07 | Performance limits | optimize | Fix workload and resources. Choose a strategy from measured bottlenecks. |
| A08 | Architecture cleanup | build | Simplify responsibilities. Verify compatibility and reversibility. |
| A09 | Faster CI | optimize | Preserve quality gates. Treat a five-minute P90 as a stretch goal. |
| A10 | Smaller footprint | optimize | Trace bundled dependencies. Verify artifact size and first-use cost. |
| A11 | Product experience | design | Observe real tasks and failure paths across devices. |
| A12 | Interaction latency | optimize | Target P95 below 500 ms. Distinguish feedback from actual completion. |
| A13 | Engineering knowledge | maintain | Give recurring questions the shortest path to authoritative evidence. |
| A14 | Context | discover | Compare the provenance, freshness, and contradictions of authorized sources. |
| A15 | Engineering review | verify | Report only reproducible impact. Obtain authorization before fixing. |
| A16 | Ongoing maintenance | maintain | Separate a one-off review from recurring work. Do not schedule by default. |
| A17 | System map | discover | Trace one example across code, decisions and failures. Only for an explicitly requested explorer, pass the evidence to design for an isolated artifact. |
| A18 | Complete product | build | Deliver the user outcome through clean-environment verification and deployment preparation. |
| P01 | 100× performance challenge | optimize | Estimate only the ceiling, bottlenecks, and validation cost for 100× throughput or 1/100 latency. |
| P02 | 100× less code | optimize | Account for generated code and dependency costs. Give equivalence checks and a rollback plan. Never compress lines to hit a count. |
| P03 | Requirements interview | discover | Return only the goal, competing interpretations, non-goals, acceptance examples, and open decisions. |
| P04 | Work breakdown | plan | Return only demonstrable slices, dependencies, the critical path, and acceptance criteria. |
| P05 | Rebuild thought experiment | plan | Separate real constraints from historical accidents. Propose parallel migration and rollback only. |
| P06 | Cut cost by 90% | optimize | Model cost per successful outcome, break-even point, holdout set, and one reversible candidate. Stop at review. |
| P07 | Challenge my proposal | discover | Give the strongest objection, two alternatives with distinct mechanisms, and evidence that would change your mind. |
| P08 | Explore before planning | discover | Trace inputs and outputs read-only. Give change scope, verification steps, and rollback criteria. Implementation is a separate stage. |
| P09 | Parallel specialists | plan | Define evidence assignments, conflict ownership, merge order, and integration checks only. |
| P10 | Context relay | handoff | Leave state for each work package. Recheck actual artifacts on resumption. |
| P11 | Red-green TDD | build | Confirm a real failure on the old version before making it pass and running regression tests. |
| P12 | Independent challenge | verify | Read expectations first. Challenge the diff with boundary, concurrency, and recovery cases. |
| P13 | Failure budget | verify | Check timeouts, partial failures, and recovery only in isolation. Report a failure matrix, recovery time, and data loss. |
| P14 | Evidence of completion | verify | Map every acceptance criterion to a command, observation, and status. |
| P15 | Visual verification | design | Inspect light and dark themes on desktop and narrow screens. Complete the keyboard path. |
| P16 | Reduce friction by 90% | design | Compare only in isolation. Keep necessary confirmations. Record steps, time, and recovery. |
| P17 | Avoid generic design | design | Produce three inexpensive prototypes for the same task. Recommend one and await selection. Leave production untouched. |
| P18 | Prevent metric gaming | optimize | Freeze the primary metric, guardrails, control, and a holdout separate from exploratory data first. Any guardrail breach is a one-vote veto; verify owns the guardrail check; score whole-suite fitness alongside the target metric. |
| P19 | Simple oracle | optimize | Compare with a reference implementation in isolation. Minimize any discrepancy in output or side effects before continuing. |
| P20 | Minimal context pack | discover | Give a one-page entry point, sample, contract, and reproduction. Check understanding in a fresh session or mark it unverified. |
| P21 | Blind comparison | optimize | Freeze versions before comparing groups. Use new samples if tuning resumes. |
| P22 | Learn from corrections | maintain | Prefer regression tests or a reproducible eval of the real failure. Compare behavior with and without the proposed change first. |
| P23 | Demonstrate a proposal | design | Show two flows for one task in offline HTML. Stop after the recommendation. |
| P24 | Prototype exit criteria | plan | Define only the hypothesis, time limit, rejection criteria, and what to discard. |
| P25 | Original baseline | optimize | Do not edit the implementation without before-state measurements. |
| P26 | Rewrite threshold | optimize | Compare approaches. Wait for confirmation before rebuilding. |
| P27 | Module boundaries | optimize | Freeze contracts before changing responsibilities or resource ownership. |
| P28 | In-place feedback | design | Measure feedback, recovery, and final result states. |
| P29 | Zero regressions | verify | Replay under identical conditions. Reject regressions. |
| P30 | Iterative selection | optimize | Start with R0. Evaluate at most R1–R3 and keep the best qualifying version. |
| P31 | Change report | deliver | Provide before-and-after measurements, screenshots, decisions per round, untested items, and rollback. |
| P32 | Refactor rather than patch | build | Freeze compatibility and failure samples. Do not replace behavior while differences remain unexplained. |
| A19 | UI experience audit | audit-ui | Freeze baselines, walk every flow per persona and device, index findings, and verify fixes. |
| A20 | Ambition ceiling | build | Name the boldest defensible version within the user's limits: mechanism, estimate, cost and smallest validation experiment. Propose only unless authorized. |
| A23 | Learning cognition | learn | Calibrate the user's level from evidence, teach one next word, keep the ledger and the curve. |
| P33 | UI test baseline | audit-ui | Freeze version, environment, data and task scripts before any UI change; replay under identical conditions. |
| P34 | Click-by-click ledger | audit-ui | Record every control and flow step with evidence that can be replayed. |
| P35 | Before/after UI report | audit-ui | Present same-state before/after evidence, change points, reasons and untested items. |
| P36 | Ambition level | setup | Record the level (default L3), accepted directions and boundaries in project guidance only after approval. |
| A21 | Modeling engagement | model | From the user's own data, produce a testable brief, a frozen holdout, baseline R0, bounded candidates, cross-perspective evidence and an on-device model package; stop at delivery or handoff. |
| P37 | Modeling brief | model | Turn the request into a testable modeling brief with confirmed field terms, primary metric, guardrails, failure examples and non-goals; at most three decision-changing questions; stop at the brief. |
| P38 | Data sources and holdout freeze | model | Register sources, audit leakage, define group or time splits, and freeze one holdout with hashes before training; stop if provenance is missing. |
| P39 | Cross-perspective evidence gate | model | Run fresh blinded lenses on evidence and a rubric; keep only evidenced findings; list conflicts and untested items. |
| P40 | On-device budget gate | model | Export, quantize and measure size, cold and warm latency, memory and energy on target devices; re-check accuracy after quantization; report untested devices. |
| A22 | Baseline governance | baseline | Establish, revise or check one versioned taste dimension baseline with definition, spec, rationale, carry and revision layers. |
| P41 | Baseline rationale | baseline | Give every rule an ID, parameters, source tier, reason, counterexample and links; annotate the design rationale without altering the clean presentation. |
| P42 | Baseline revision | baseline | Propose a versioned diff with impact and regression checks; never rewrite history or fork a private baseline. |
| P43 | Level audit | learn | Estimate the level per domain from evidence with confidence; ask at most one self-audit question. |
| P44 | Vocabulary ledger | learn | Record term, source, status and evidence; separate demonstrated from inferred. |
| P45 | Learning report | learn | Give the curve, inflection points, ledger and next three words, each linked to an event. |
| A24 | Parallel swarm | swarm | Execute a bounded fan-out on one goal: declare the shape and selection rule, give each worker an exclusive scope, and return one evidence-backed report. |
| P46 | Swarm frame | swarm | Fix the done predicate, shape (partition, race, gauntlet, exploration), worker count, budget and selection rule before spawning. |
| P47 | Swarm drain | swarm | Give each worker a standalone brief with exact scope, verification method and report contract; check each result for evidence, SHAs and method. |
| P48 | Swarm report | swarm | Deduplicate, attribute and rank findings; gaps and dropouts never count as passes; return one consolidated report. |

## Named workflows

See the [seven-step rebuild](rebuild.md) for P25–P31. Choose one current owner by intent. Treat the other codes as constraints or later stages. Review gates, pending prototype choices, and missing baselines still stop the work. Let evidence determine order: reserve blind samples before optimizing, for example. Do not execute the entire list mechanically.

- Grill: P03 + P07 as a [bounded interview](../../ambition-discover/SKILL.md), not two reports.
- Build a new product: A01 A04 A11 A18
- Refactor a cross-platform Flutter app: A05 A07 A08 A11
- Polish a native macOS app: A07 A10 A11 A12
- Refactor an enterprise backend: A04 A05 A07 A08
- Take over an unfamiliar codebase: A13 A14 A17
- Set up an AI-native engineering environment: A02 A04 A13 A14
- Run extended unattended development: A02 A03 A04 A18
- Run a pre-release quality sprint: A05 A07 A11 A15
- Maintain a project weekly: A06 A09 A15 A16
- Rebuild a system: P25 P26 P27 P28 P29 P30 P31
- Train and ship a model: A21 P37 P38 P25 P30 P40 P39 P14
- Push performance limits: P01 P18 P19 P21 P14
- Set the ambition dial: P36 A20
- Learn a domain: P43 P44 P45
- Learn from a task: A23 P44
- Fan out a swarm: A24 P46 P47 P48 P14
- Race candidates: A24 P46 P47 P21 P48
- Independent verification swarm: A24 P47 P48 P12 P14
- Start a project: P03 P20 P24 P04 P11 P14
- Reduce costs: P06 P18 P11 P21 P14
- Refactor a legacy system: P20 P02 P05 P04 P11 P32 P12 P14
- Redesign an interface: P03 P23 P16 P15 P14
- Audit a UI across devices: A19 P33 P34 P15 P31
- Establish or revise a taste baseline: A21 P37 P38 P14
- Original recommended sequence: P03 P01 P07 P04 P11 P12 P14
