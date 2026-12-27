# Learning ledger and curve

One user-level store holds the learning record across projects. Default location: `~/.claude/ambition/learning/`. Ask before the first write and confirm the path. Never put the store in a project repository, never store secrets, credentials, private paths or other people's data, and tell the user where it lives and how to delete it.

## Files

- `vocabulary.jsonl` — one term per line, append-only:

  `{"term":"idempotency","domain":"software","definition":"…","source":"https://…","status":"used","first_seen":"2026-12-27","last_used":"2026-12-27","evidence":"2026-12-27-001","basis":"demonstrated"}`

  `status` is one of `seen`, `understood`, `used`, `changed`. `basis` is `demonstrated` when the user showed it and `inferred` when only the agent thinks so. Keep the definition to one line and always include the source; when no source was retrieved, write `source: null` and `basis: inferred`.
- `curve.jsonl` — one snapshot per event, append-only:

  `{"date":"2026-12-27","domain":"software","level":"used","event":"used idempotency correctly in a retry decision","evidence":"2026-12-27-001","confidence":"medium"}`

  A curve point is an event, not a self-rating: the first correct use in a decision, the first correction of the agent, the first challenge to the frame. The level is one of the four rungs; the curve is reconstructed from the file, never edited in place.
- `profile.md` — the current view: per-domain level, confidence, evidence count and the next three words. Regenerate it from the two logs; do not let it drift.

## Writing rules

- Ask before the first write. After that, append during learning turns without asking again, and say what was recorded in one line.
- An event id is a short stable key such as `2026-12-27-001`; the report links to it.
- Mark inference as inference. Never upgrade a term from `inferred` to `demonstrated` without an observation from the user.
- On a correction, append a new event that supersedes the old one; never delete history.
- If the store is missing, read-only or unavailable, return the entries in the reply and say they were not saved.

## Report outline

1. Curve per domain with the key inflection points, each linked to an event.
2. Vocabulary ledger grouped by status, with sources.
3. What the user demonstrated versus what the agent inferred.
4. The next three words, each with why it is the next rung and one place to use it.
5. Untested or unverified areas; never claim a level the evidence does not support.
