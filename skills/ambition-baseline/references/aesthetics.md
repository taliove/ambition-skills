# Design axes, proportions, standards and rationale markers

Use this catalog when the baseline dimension is visual or interactive. Cite the specific standard or proportion; do not cite this file as the authority. Project tokens and existing components win when they are more specific.

## Axes

- **Horizontal axis:** reading order, time order, flow order, task path. Use it to explain why an element sits before or after another.
- **Vertical axis:** importance, hierarchy, primary versus secondary content. Use it to explain why an element is above or below another.
- **Depth axis:** focus, modal layers, overlays, elevation, z-index. Use it to explain what is in front and what recedes.
- Every axis annotation names the direction and the relationship it proves (alignment, sequence, priority, containment).

## Proportions and grids

- **Golden section:** ratio 1:1.618, golden rectangle, golden point, golden line, golden spiral. Use for composition or a focal point; record the exact construction.
- **Rule of thirds and other divisions:** thirds, halves, √2, 4:3 and 16:9 composition. State when a rule is decorative and when it drives layout.
- **Spacing grid:** 8-point base with a 4-point half step; consistent outer margins; shared edges.
- **Baseline grid:** text baselines align across columns; line height scales with measure and type size.
- **Type scale:** modular scale such as 1.125, 1.25, 1.333 or 1.5; dense UI may use a 1 px step; record the scale and the body size.
- **Measure:** about 40 CJK characters (`40ic`) or 45–65 Latin characters (`65ch`) for long body text.
- **Whitespace:** negative space around a focal element; prefer space before containers or dividers for grouping.
- **Colour ratio:** roughly 60% dominant, 30% secondary, 10% accent; keep the accent small and map one meaning to one colour.
- **Target size:** at least 44 pt on touch platforms, 48 dp on Android, with spacing between targets.
- **Contrast:** at least 4.5:1 for body text and 3:1 for large text and meaningful UI; cite WCAG or APCA.

## Industry standards

- **Apple Human Interface Guidelines:** Layout, Typography, Color, Materials, Motion, Haptics, Accessibility, SF Symbols, and the platform-specific guidance for iOS, iPadOS, macOS, watchOS, tvOS and visionOS.
- **Material Design 3:** adaptive layouts, colour roles, typography, motion and state layers.
- **Fluent 2, IBM Carbon, Shopify Polaris:** use as cross-platform references where they fit; do not mix their tokens with Apple or Material tokens.
- **WCAG 2.2 / 3.0 and APCA:** contrast, focus, keyboard, target size, motion, text resizing, semantics.
- **Gestalt principles:** proximity, similarity, closure, continuity, common region.
- **Interaction laws:** Fitts (target size and distance), Hick (choice count and time), Miller (chunking), Jakob (familiar conventions).
- **Platform conventions:** navigation, back, share, overflow, keyboard focus and system chrome. Adapt, do not mechanically imitate.

## Brand construction

- Logo geometry grid, arc radii, clear space, minimum size, monochrome and dark/light variants.
- Wordmark, type family, palette, icon family, graphic language, material and texture (for example facets, highlights, shadows).
- Brand story mapped to visual elements: which meaning each mark, colour, shape or motion carries.
- Motion signature: brand curve, duration, rhythm and reduced-motion alternative.

## Rationale markers

Markers make the reason visible on the artifact. Each marker carries an annotation record from the [baseline schema](schema.md).

- **Axis and alignment markers:** horizontal or vertical guides, centerlines, shared edges, baseline alignment.
- **Proportion markers:** golden-section line or point, thirds, grid columns, ratio brackets.
- **Safe-zone and clearance markers:** logo clear space, margins, minimum size, safe areas, touch target bounds.
- **Spacing and type markers:** spacing scale callouts, type size and line-height labels, measure width.
- **Colour and surface markers:** token names, contrast pairs, surface levels, elevation and radius callouts.
- **Motion markers:** timeline, duration, easing curve, choreography and reduced-motion state.
- **Callout markers:** numbered note that points at the element and names the rule ID.

A marker that does not name a rule, parameter or relationship is decoration, not rationale.

## Dimensions beyond brand

The same five-layer schema applies to every dimension below. Use the project's own words for the dimension name; these are starting points, not a fixed list.

| Dimension | What the baseline defines |
| --- | --- |
| Brand | Logo derivation, story and meaning, identity, palette, type, material, assets and revision history. |
| Interaction and experience | Task flows, feedback, loading, empty, error, success, disabled and recovery states, zero-learning triggers and visual guidance. |
| Motion and haptics | Durations, easing, choreography, reduced-motion behaviour, haptic patterns and elasticity. |
| Copy and naming | Product and agent naming, voice and tone, error and empty-state copy, bilingual and mixed-language rules. |
| Information architecture | Navigation, hierarchy, search, cuts or views, sidebars and detail relationships. |
| Multi-persona and cross-device | Persona scripts, device matrix, platform differences, responsive and adaptive rules, safe areas. |
| Accessibility | Contrast, keyboard path, screen reader, large text, reduced motion, RTL and focus. |
| Security and privacy | Permission boundaries, secret handling, redaction, remote-only test limits and evidence rules. |
| Release and evidence | Versioned checks, reproducible evidence, rollback and release verdict rules. |
| Knowledge and decisions | Glossary, ADRs, mistake ledger, playbooks, provenance and expiry conditions. |
| Collaboration and delegation | Ambition level, proactive ceiling, question budget, scope budget and authorization boundaries. |
| Long-term maintenance | Versioning, deprecation, compatibility cleanup and decision traceability over time. |

Do not create a skill per dimension. Add a dimension file under `baselines/` and reuse `ambition-baseline`.
