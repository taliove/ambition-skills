# On-device budget gate

## Targets

Support the platform the app ships on:

- Core ML for iOS and macOS;
- LiteRT for Android;
- ONNX Runtime for cross-platform or desktop.

## Budget gate fields

Measure on the real target device and record:

- artifact size in MB and the increase in app package size;
- cold start (load or compile) time separate from warm inference;
- warm latency p50 and p95;
- peak memory;
- energy when measurable;
- compute unit (Neural Engine, GPU, CPU) and OS version;
- the device matrix and every untested device.

Define hard thresholds with the user. If the user has no numbers, propose a budget (for example under 50 MB, under 200 ms warm p95) and ask for confirmation; do not silently invent one.

## Quantization

- Export first, then quantize: float16, int8 post-training quantization with a representative calibration set (roughly 100 to 500 samples), palettization or 4-bit only where the deployment target allows it.
- Small networks are more sensitive to quantization; keep quantization-aware training as the fallback when accuracy drops too far.
- Re-test accuracy and calibration on the frozen holdout after quantization and record the numeric difference between outputs; keep pre-quantization numbers labeled as such.
- Re-tune the abstain threshold only on the validation split, never on the holdout.

## When the budget fails

- Try a smaller backbone, distillation, a different input resolution or an early-exit design.
- Report the trade-off instead of hiding it; a fine-grained task may need resolution that the budget cannot afford.
- A failing gate is a failed candidate, not a ship decision.
