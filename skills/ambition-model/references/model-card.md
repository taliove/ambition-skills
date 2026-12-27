# Model package and model card

## Package layout

Deliver one directory the app team can integrate:

- `model/` weights or the trained artifact;
- `calibration/` calibration set, threshold and abstain policy;
- `labels.json` label ids and names;
- `infer.py` inference entry point and `export/` for Core ML, LiteRT or ONNX artifacts;
- `eval_report.json` metrics, per-group scores, seeds, confidence intervals and the split manifest hashes;
- `model_card.md` and `untested.md`;
- configuration with seed, versions and data hashes.

## Model card fields

- Intended use and the visible decision; non-goals and users.
- Data sources and label definition (short datasheet summary), with consent and license.
- Evaluation: per-slice and worst-group scores with confidence intervals, seeds and the frozen holdout result.
- Calibration and abstain threshold; what the app does when the model is unsure.
- On-device numbers with the device matrix and untested devices.
- Known failure modes and a counterexample that breaks a claim.
- Rollback: the previous model or artifact to restore.

## Write for the reader's level

Open with one or two plain sentences: what the model does, what it gets wrong, what happens when it is unsure. Put the terms in an appendix. A beginner should be able to judge the result; an expert should find the evidence to verify it.

## Handoff

Hand app integration to [build](../../ambition-build/SKILL.md) and independent re-verification to [verify](../../ambition-verify/SKILL.md). Do not publish or deploy automatically.
