# From a rough request to a reusable brief

## “Cache the orders page. Make it faster.”

A slow click can mean the page gives no feedback or that the data arrives late. Measure time to first feedback separately from time to a usable result. Testing only cache hits can hide slower cold starts or, worse, show someone else's orders faster.

```text
Help customers see their latest authorized orders sooner. Trace a real query and measure click-to-feedback and click-to-correct-list times. Hold data volume, device, and network constant. Measure both cold and warm paths. Treat caching as an option, not a requirement. Use the bottleneck evidence to implement a reversible local change without altering the API or access rules. Retest the same inputs, including account switches, refresh after edits, and retries after failure. Reject any change that shows another customer's orders, serves stale results, or raises error rates. Supply before-and-after samples, rerun steps, untested conditions, and a rollback point. Measure the baseline first if missing. Do not publish.
```

## “Payment callbacks sometimes repeat. Analyze only, no changes.”

Duplicate delivery is different from double charging. Idempotency means that receiving one business event several times has only one business effect. The rewrite sharpens the diagnosis without authorizing a fix.

```text
Investigate repeated payment callbacks in read-only mode. Trace one redacted event from receipt through the idempotency check to the ledger. Distinguish repeated delivery, duplicate records, and repeated financial effects. Use existing tests or logs to show what supports and contradicts each explanation. If evidence is missing, identify the smallest check that would resolve it. Report the most likely cause and what you still cannot rule out. Do not replay live requests, change files, or implement a fix.
```
