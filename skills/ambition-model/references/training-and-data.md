# Baseline R0, data-centric iteration and experiment budget

## Modality default baselines

Start from the simplest defensible baseline for the modality; the user must not need to name a model.

| Modality | Baseline R0 | Strong candidates |
| --- | --- | --- |
| Tabular | linear or gradient-boosted trees (LightGBM or CatBoost) | AutoGluon stacking; TabPFN for small tables (up to about 1,000 rows) |
| Image | frozen pretrained features (timm or DINOv2) plus a linear probe | fine-tune a timm backbone; detector for boxes |
| Text | keyword or TF-IDF baseline; sentence-transformer embeddings plus linear head | fine-tune a small transformer |
| Audio | log-mel statistics or a pretrained audio embedding | small CNN or transformer |
| Time series | seasonal naive or statistical baseline | gradient boosting on lag features |
| Multimodal | late fusion of per-modality embeddings | CLIP-style shared embedding |

Record R0's cost, failure samples and metric before any improvement attempt. Do not start from a deep model for tabular data; tree models remain strong at medium scale.

## Candidate loop

- Pre-register at most a few candidates per batch and change one conceptual factor at a time.
- Candidate families: data cleanup and label noise, new sources and filtering, model family, augmentation or pretraining, calibration.
- Fixed seeds, same splits, same configuration files; keep the incumbent and bank the best qualifying version.
- Stop on no gain, budget exhaustion or the stopping condition in the brief.

## Labels: noisy, few or none

Pick the branch that matches the label situation:

- **Labels with noise:** run confident learning (cleanlab) to find wrong labels and estimate noise before any model upgrade.
- **Few labels, many unlabeled:** pretrained features plus a linear probe, then semi-supervised training (FixMatch-style) once a small labeled seed exists.
- **No labels:** self-supervised pretraining (DINOv2-style for images) gives features, not a classifier; weak supervision (Snorkel-style labeling functions) needs coverage and conflict checks; active learning (modAL-style) only starts after an initial model exists.
- **Multiple sources:** audit source quality and run filtering experiments; more rows are not automatically better data.
- Fine-grained tasks (for example dish recognition) often need higher input resolution, which competes with the on-device budget; note the trade-off before tuning.

## Experiment budget and concurrency

- Set a per-round budget (GPU-minutes or money), a parallelism limit and a stop rule before launching.
- Use a scheduler such as Optuna, Ray Tune or AutoGluon for parallel trials; log every run to a tracker (MLflow or a local JSONL).
- Keep the configuration (seed, versions, data hashes, hyperparameters) reproducible from one file.
- Budget and schedule are proposals unless the user authorizes the spend.
