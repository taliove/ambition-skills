# Baseline schema: definition, spec, rationale, carry, revision

Use this schema for every dimension. A baseline that omits a layer is incomplete; record the gap as **unverified** rather than silently filling it.

## File layout

Keep baselines in the project, not in an installed skill directory:

```text
baselines/
  INDEX.md                 # dimension, owner, path, version, status
  glossary.md              # the user's words -> operational definition -> counterexample
  <dimension>.md           # the baseline itself
  <dimension>.annotations.md   # optional sidecar annotation layer
  <dimension>/revisions.md     # optional history when the baseline file would get long
```

`baselines/INDEX.md` lists each dimension with its owner, path, current version, status (`draft`, `active`, `deprecated`) and last change. Keep one authoritative source per dimension; link to it instead of copying it.

## Baseline frontmatter and sections

```markdown
---
id: brand
dimension: brand
version: 1.0.0
status: active
updated: YYYY-MM-DD
owner: <team or role>
---

# <Dimension> baseline

## Definition
## Spec
## Rationale
## Carry
## Revision
## Checks
```

- **Definition:** the user's own words, the operational definition, scope and non-goals, and one counterexample that looks like the concept but is not.
- **Spec:** numbered rules with parameters. Cite a standard, a proportion or a measured value; if the rule is qualitative, say how a reviewer judges it.
- **Rationale:** the rule table below. Every spec rule ID appears exactly once.
- **Carry:** files, tokens, components, pages, interactions, motion specs and technical options. Mark `exists`, `proposed` or `unverified`.
- **Revision:** version history, newest first. Each entry records what changed, why, affected artifacts and the check that was rerun.
- **Checks:** the result of the schema checks, with `pass`, `fail` or `unverified` per item.

## Rule and rationale record

| Field | Meaning |
| --- | --- |
| `id` | Stable ID such as `BR-001` (dimension prefix plus number). Never reuse an ID after retirement. |
| `rule` | The rule in one sentence. |
| `parameters` | Measurable values: px, ratio, duration, curve, contrast, breakpoint, token name. |
| `source` | One of the source tiers below, with the exact citation. |
| `reason` | Why the rule exists, in plain language. |
| `counterexample` | A concrete case that looks acceptable but violates the rule. |
| `links` | Token, component, file, page or annotation IDs that implement or illustrate it. |

### Source tiers and conflict resolution

1. **Platform standard:** Apple Human Interface Guidelines, Material 3, Fluent 2, WCAG, platform conventions. Cite the page or criterion.
2. **Mathematical proportion or grid:** golden section, thirds, 8-point grid, type scale, contrast ratio.
3. **Brand meaning or story:** the company or product expression the element carries.
4. **Reference case:** a site, product or designer study. Record the source and what was adapted, not copied.
5. **Measured data:** an observation from the product, a test or a real user.

When sources conflict, prefer the higher tier and record the exception and its reason. Measured data may overturn a lower tier when the measurement is repeatable; say so in the rationale record. Do not mix a preference with a standard without saying which one it is.

## Annotation layer (design rationale markers)

The presentation artifact stays clean. The annotation layer explains why it looks the way it does and can be toggled on and off. Use a sidecar by default; embed annotations in a self-contained HTML or SVG artifact only when it has a visible toggle and the clean view is still the default.

Each annotation record has:

| Field | Meaning |
| --- | --- |
| `id` | `AN-001`; unique within the dimension. |
| `rule_id` | The rule it demonstrates; must exist in the rationale table. |
| `kind` | `axis-horizontal`, `axis-vertical`, `axis-depth`, `alignment`, `centerline`, `golden-section`, `golden-point`, `safe-zone`, `spacing`, `type-scale`, `color-token`, `motion-timeline`, `callout`. |
| `target` | Artifact, page or element the annotation is drawn on. |
| `geometry` | Coordinates, ratio, guide line or region; use the artifact's own coordinate system. |
| `label` | Short text shown next to the marker; it names the rule and parameter. |

A design file without annotation records is presentation only, not a baseline. An annotation whose `rule_id` does not resolve fails the check.

## Revision rules

- **Version:** `MAJOR.MINOR.PATCH`. Major changes a principle or breaks a token/component contract; minor adds a rule or artifact; patch fixes wording or a reference.
- **Entry:** version, date, change, reason, affected artifacts, regression check and result. Keep the old entry; never rewrite history.
- **Diff:** a revision proposes added, changed and retired rules. Retired rules stay in the table marked `retired` so old artifacts can still cite them.
- **Future work:** a UI or taste change cites the rule ID it follows or proposes a baseline diff. It does not create a parallel private baseline.

## Schema checks

Run these checks read-only and report each as `pass`, `fail` or `unverified`:

1. Required sections and frontmatter fields exist; `status` and `version` are valid.
2. Every spec rule has an ID, parameters (or a qualitative judging rule), a source tier and a counterexample.
3. Rule IDs are unique and every rationale row resolves to a spec rule.
4. Every annotation resolves to a rule and has geometry plus a label.
5. Every carry link resolves to an existing path, token or component, or is marked `proposed`/`unverified`.
6. Revision history is ordered, versioned and has no duplicate version.
7. No unresolved placeholders (`TODO`, `TBD`, `<...>`).

## Minimal template

```markdown
---
id: <dimension>
dimension: <dimension>
version: 0.1.0
status: draft
updated: YYYY-MM-DD
owner: <owner>
---

# <Dimension> baseline

## Definition
- User words: "<verbatim phrase>"
- Operational definition: <one sentence>
- Not this: <counterexample>

## Spec
- `<PREFIX>-001` <rule> — parameters: <values>; source: <tier + citation>.

## Rationale
| ID | Rule | Parameters | Source | Reason | Counterexample | Links |
| --- | --- | --- | --- | --- | --- | --- |
| `<PREFIX>-001` | <rule> | <values> | <tier> | <why> | <case> | <links> |

## Carry
- `exists` / `proposed` / `unverified`: <path, token, component, page, motion spec or option>.

## Revision
| Version | Date | Change | Reason | Affected | Check |
| --- | --- | --- | --- | --- | --- |

## Checks
- <check>: pass / fail / unverified.
```
