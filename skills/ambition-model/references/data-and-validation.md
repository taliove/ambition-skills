# Data sources, leakage audit and the frozen holdout

## Register every source

Before any training, record one row per source:

- owner, collection date, consent or license, retention limit;
- group key (subject, session, site, device, account) and time key;
- label source and label quality (human, weak, derived);
- whether personal data is involved and whether it leaves the device.

Missing provenance stops the work. Use datasheet fields when a source is reused.

## Audit leakage before splitting

Check the eight common classes and record the result for each:

1. Preprocessing or feature selection fitted before the split.
2. Oversampling or augmentation before the split.
3. Duplicate or near-duplicate samples across splits (hash and perceptual hashing).
4. Group dependence: one subject or source in both train and evaluation.
5. Temporal leakage: training on the future.
6. Test set reused for tuning or model selection.
7. Training on labels derived from the same target.
8. Features that encode the answer or an identifier of the source.

When production samples exist, run adversarial validation to see whether the training data is distinguishable from production.

## Split recipe

- Default to `GroupKFold` or `StratifiedGroupKFold` on the group key; `LeaveOneGroupOut` when sources are few and each is a domain.
- Use `TimeSeriesSplit` when time matters. Fit preprocessing, feature selection and resampling inside every fold.
- Compare by grouped cross-validation; open the frozen holdout once, for at most three pre-registered confirmation candidates. Log each opening.
- Record the split manifest with content hashes before training; any later change creates a new manifest.

## Generalization protocol

- Never select a model or threshold on the target domain or on production data.
- Report the leave-one-source-out mean and spread, plus the worst-group score; this is an estimate, not a guarantee for a new source.
- Do not tune on the validation set until it stops improving without a held-out check: prefer nested cross-validation, or CV selection plus one frozen holdout.

## Significance

- At least three seeds per candidate (or state that variance is unverified); report mean and confidence interval.
- Paired comparison on a shared holdout: McNemar test for classification; on repeated cross-validation, a corrected resampled t-test or Wilcoxon.
- Bootstrap confidence intervals grouped by source, not by row.
- Never report a single run as the result.

## Calibration and abstention

- Report a reliability diagram and ECE; fit temperature scaling on validation only.
- Re-check calibration on the held-out group: post-hoc calibration can degrade under shift.
- Produce a risk–coverage curve and choose the abstain threshold from the app's error budget; conformal prediction can give a distribution-free marginal coverage guarantee.
- Store the calibration artifacts with the model.
