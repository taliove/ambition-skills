---
name: ambition-model
description: Build, evaluate, calibrate or ship a prediction or recognition model from the user's own data. Covers baseline R0, bounded multi-version iterations, new data sources, grouped cross-validation, a frozen holdout, on-device budgets, a model package and cross-perspective evidence gates. Use when the outcome is a trained model or its evaluation, not tuning the speed of an existing one.
---

# Model the task, prove it generalizes, then ship the package

**Intake or routing only?** If the request starts with “Intake only”, or only routes, simulates intake, or limits the work to stating the intended outcome, reply with one sentence giving the intended outcome and stopping point, then stop. Do not read files, search, inspect the project or ask questions, even when later text describes a full task.

Read the [shared contract](../ambition/references/contract.md) and the [brief reference](references/brief.md) first. Never assume the user's level: pair plain words with the expert term and give a recommended default.

1. **Understand and rewrite the request.** Follow [brief](references/brief.md): separate the goal from the proposed method, ask at most three decision-changing questions, look up the field's terms against real sources, and turn the result into one testable modeling brief with a failure example. Borrow the [reframe](../ambition-reframe/SKILL.md) method.
2. **Register data sources and freeze the holdout.** Follow [data and validation](references/data-and-validation.md): record provenance, group keys and label source, audit the leakage classes, choose group or time splits, and hash-freeze one holdout that opens once. Missing provenance stops the work.
3. **Establish baseline R0 and iterate in bounded candidates.** Follow [training and data](references/training-and-data.md): start from the modality default, record cost and failure samples, then test pre-registered candidates inside an experiment budget with seeds, confidence intervals and paired tests. Borrow P25, P18, P21 and P30.
4. **Check generalization, calibration and abstention.** Run grouped cross-validation and report the worst-group score; open the frozen holdout once for at most three pre-registered confirmation candidates. Record calibration and a risk–coverage curve with an abstain threshold.
5. **Pass the on-device budget gate.** Follow [on-device](references/on-device.md): export to Core ML, LiteRT or ONNX Runtime, quantize, re-test accuracy on the frozen holdout, and measure size, cold and warm latency, peak memory and energy on the target devices.
6. **Challenge the work from several sides.** Follow [cross-check](references/cross-check.md) twice: after the brief and after evaluation. Use fresh blinded reviewers who receive evidence and a rubric, not the author's conclusion; drop findings without evidence; list conflicts and untested items.
7. **Deliver the model package and hand off.** Follow [model card](references/model-card.md): weights, thresholds, labels, inference script, eval report, model card in plain language first, and untested items. Hand integration to [build](../ambition-build/SKILL.md) and independent re-verification to [verify](../ambition-verify/SKILL.md). Never publish automatically.

Every report ends with a ceiling line (A20). For the inference speed, size or cost of an existing model without changing its training or data, use [optimize](../ambition-optimize/SKILL.md).
