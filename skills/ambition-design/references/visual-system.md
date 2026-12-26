# Visual system and data-dense UI

Use when a screen must read as a coherent product surface: choosing colour roles, composing cards on a wide canvas, adding data displays, or making states and sample content feel like a real product. Read the [layout reference](layout.md) for structure, spacing, containers and adaptation, and the typography rules in the [design skill](../SKILL.md) for type hierarchy.

## Colour roles and discipline

- Define tokens by role before picking values: canvas, surface, nested surface, text (primary, secondary, muted), border/divider, accent, semantic (positive, caution, danger) and focus. Reuse the project palette; when none exists, create the tokens once and apply them everywhere.
- Warm or cool neutrals are fine. Keep large areas near-neutral and let one accent carry primary actions, current selection and key data. Keep the accent's total area small (roughly under 10% of the screen); secondary actions use neutral fills or outlines.
- A dark surface can create rhythm and emphasis inside a light theme; it is not the same thing as a dark colour scheme. Keep the same accent on it and meet text contrast on every surface (at least 4.5:1 for body text).
- Use extra hues only as small semantic marks: two or three category dots, status colours, or a map's water and vegetation. One meaning always maps to one colour.
- Never rely on hue alone: pair status colour with an icon, label or shape. Check contrast and tokens in both light and dark schemes.

## Surfaces and framing

- Order levels as canvas → sheet → card → nested panel. Separate levels with spacing, a subtle border or a nested surface before reaching for shadows.
- Use one radius and padding scale per level; a nested panel takes a smaller radius than the card that holds it. Keep dividers low-contrast and add fewer of them rather than more.
- For a mockup or prototype presentation, a generous outer frame (padding, a large rounded sheet on the canvas) helps the screen read as one composed object. Keep the frame quieter than the product UI.

## Composition and density

- Group content into modules with one job each: status, current focus, schedule, integrations, trend. On wide screens a bento grid with unequal column spans creates hierarchy; let one band span several columns as an anchor, usually a summary or trend row.
- Alternate dense and calm regions: give the primary number or chart breathing room while lists stay compact. Balance columns by visual weight, not by equal card height.
- Design the scan path: most important state first, then the action, then detail. The eye should hit the primary number or CTA before tiny labels. Keep uppercase eyebrows short and letter-spaced, headings tight, and numerals aligned with tabular figures and consistent units and precision.
- Avoid a wall of equal cards. Rank importance through span, light/dark surface, number size and placement.

## Data display

- Use one geometric language for charts: the same corner radius, stroke weight and label placement. Prefer rounded bars, rings, sparklines, heatmap grids, calendar dots and progress bars over heavy chart chrome.
- Each chart answers one question. Highlight one series or value in the accent colour and leave the rest neutral. Add a labelled target, baseline or previous-period marker when it changes the decision.
- Keep labels at readable size and pair the value with its label and comparison. Do not hide values the user acts on.
- On a dashboard, pair a compact KPI (big number, small label, delta or sparkline) with a fuller detail view. Give empty, loading and error states the same visual language.

## Product micro-states and components

- Give each state a visible, consistent treatment: status dots and badges, counts in tabs, checkboxes, toggles, progress bars, streaks, live and up-next labels. One meaning maps to one colour and shape.
- Use pill chips for filters; keep active, hover, focus and disabled states distinct in both themes. Make targets large enough to touch and keep focus rings visible.
- Prefer real controls over decorative text: tabs with counts, segmented pickers, filters that actually filter, inputs with clear labels.

## Content and iconography

- Write realistic domain copy with concrete names, values, units and a consistent voice; no lorem ipsum or generic placeholder labels. Sample data should still be plausible and formatted like production data.
- Use a coherent icon family: consistent stroke weight, corner radius and size; rounded tile backgrounds for app or feature marks. Light illustration or maps can soften a dense screen but stay subordinate to the data and never replace labels.

## Verify

- Check tokens in light and dark: the accent appears only where intended, text and icons meet contrast, numbers align, and nothing clips.
- Step back and check the hierarchy at arm's length: primary state, CTA and key chart are visible first; there is no wall of equal cards.
- Check chart labels and target markers, empty/loading/error states, realistic content and one consistent icon style across the screen.
