# Layout: structure before decoration

Use this when the work is page structure, responsive behavior, navigation containers, dense data, scrolling, or directionality. It adapts the Apple Human Interface Guidelines Layout chapter and its related pages to web, desktop, mobile, TV and spatial interfaces. Project tokens and existing components win when they are more specific; do not copy platform chrome.

## Visual hierarchy

- Order content by importance in the natural reading direction: top to bottom, leading to trailing. Support right-to-left locales instead of hard-coding left alignment.
- Align items so the eye can scan one edge; people read alignment as relationship. Use indentation only for subordinate levels.
- Group related items with space first, then a container or separator. Prefer padding and alignment inside a group over nested boxes; a box approaching its parent's size stops communicating separation.
- Hide secondary detail behind progressive disclosure (details/summary, menus, disclosure controls, expandable sections). Keep the most-used controls visible at the top level.
- Differentiate controls from content by contrast, elevation or a translucent floating surface, not a heavy opaque band. Let full-bleed media run beneath floating bars; use a soft edge fade or blur so controls stay legible without cropping the subject.
- When a background image would be hidden by a sidebar or panel, extend it with a mirrored, blurred continuation instead of leaving an arbitrary crop.

## Adapt to available space, not device names

- Lay out from the container's actual width and height (container queries, breakpoints, size classes), not from a guessed device or orientation. Test compact and regular width and height combinations.
- Keep functionality the same across sizes; change only how much is visible. At larger widths, promote a compact navigation bar to a sidebar or reveal items previously in an overflow menu.
- Respect safe areas and system chrome: use safe-area insets for notches, rounded corners, home indicators and browser bars; keep controls clear of toolbars, window controls and camera housings. On TV, keep primary content inside roughly 5–8% margins; on macOS/web, avoid critical actions at the bottom edge that a resized window or mobile browser bar can cover.
- Let content set container height. At larger text sizes or browser zoom, rows grow, horizontal pairs stack, and columns reduce rather than clipping, overlapping or truncating. Keep icons that carry meaning in proportion to text.
- Reflow rather than letterbox: scale background art to fill the new aspect ratio without changing its ratio; extend artwork beyond the standard crop for very wide or tall windows.
- Test the smallest and largest layouts first, plus large text, long localized strings and right-to-left. Verify real resize, orientation and multitasking states, not only a static desktop frame.

## Guides, margins and spacing

- Use consistent outer margins and a spacing scale; align elements to a small set of shared edges and grid columns.
- Cap reading measure for long text (see Typography) and center or constrain the content column on wide screens instead of stretching it edge to edge.
- Give interactive targets generous padding and separation so hover, focus and touch effects do not collide with neighbours. Keep at least one comfortable target gap (about 8 px web / 16 pt spatial; focus rings and 3D hover effects need more).
- Keep partially visible carousels or overflow content symmetrical on both edges so the cut is clearly intentional.

## Lists, tables and collections

- Use lists and tables for text; use a collection or grid for image-heavy content. Use an outline or tree for hierarchy and a table for flat sortable data.
- Keep row text short and column headings as short noun phrases. Let users resize columns; if truncation is unavoidable, a middle ellipsis preserves both ends.
- Give clear selection feedback. Navigation lists keep the current row highlighted; option lists confirm briefly. Keep expansion state when users return.
- Use grouped styles, headers and spacing to show sections; alternating rows only when they help track wide columns. Avoid dynamic reflow while a person is reading unless they triggered it.
- Use one disclosure control per view, place it beside the content it reveals, and label what it discloses.
- In side-by-side panes (split view), highlight the selection in every pane that leads to the detail, set sensible minimum and maximum pane sizes, keep dividers thin but visible, and give a way to restore hidden panes. Prefer a split view for supplementary information over opening another window; open new windows only when parallel work benefits.

## Navigation and containers

- Use tabs for closely related, mutually exclusive views: keep each pane self-contained, label it with a short noun, show no more than about six tabs, and avoid overflow or a dropdown for switching tabs.
- Use a tab bar for navigation between sections, not for actions on the current view; keep it visible and do not hide or disable destinations when content is empty. Explain the empty state instead.
- Use a sidebar for broad hierarchies and allow collapsing; keep the selected path visible. In narrow widths, transform it into a compact navigation pattern.
- On small screens or TV, avoid more than two or three controls side by side in one row; let primary text buttons span the width.
- Keep window and pane titles singular and clear; avoid custom window chrome where the platform provides it.

## Scrolling

- Support native scrolling and keyboard scrolling; do not re-implement momentum or rubber-banding.
- Make scrollability apparent: show a partial next item or edge fade when scrollbars are hidden. Auto-scroll only to keep the selection, insertion point or focused control in view.
- Never nest scroll regions on the same axis; perpendicular nesting is acceptable when the inner region has a clear boundary.
- Use a scroll edge effect only behind floating controls, one per view, and keep its height consistent across panes.
- Set sensible zoom limits; if you offer paging, keep one screen per page and expose a page indicator instead of a duplicate scrollbar.

## Labels and static text

- Use labels for short read-only text; use inputs for editable text and a text area for long content.
- Convey relative importance through label colour tokens or weight, not by styling every line. Let useful labels (errors, addresses, identifiers) be selectable.

## Right-to-left and direction

- Mirror layout, alignment and directional icons for RTL. Align paragraphs by their own language, not only the interface direction, and keep list alignment consistent.
- Flip back/forward controls, progress and ordered sequences; preserve the direction of controls that point to a real-world direction.
- Never flip numerals, logos, universal symbols, photographs or general artwork. Reverse the order of ordered images instead. Flip only icons whose meaning is reading direction or forward/backward motion.
- Balance scripts visually when uppercase Latin sits beside Arabic or Hebrew; adjust size or spacing rather than forcing the same cap height.

## Spatial and 3D layout

- Center important content in the field of view, avoid anchoring content to the head, and keep distracting motion in the periphery.
- Use depth to separate large or important surfaces; do not add depth to text or small controls, and do not change depth so often that the eye must refocus.
- Use fixed scale only for non-interactive objects that should match real size; interactive content uses dynamic scale.
- Keep interactive targets apart (for gaze or hover effects, about 60 pt between centres and at least 16 pt gap), avoid overlapping controls, and let people use the experience with minimal physical movement.
- Show 3D content inline sparingly and inset; use a dedicated volume or immersive space for larger 3D scenes.

## Verify layout

Check the narrowest and widest widths, short and tall heights, 200% text zoom, long localized strings, RTL, keyboard focus order and safe areas. Confirm nothing clips, overlaps, hides behind chrome or requires horizontal scrolling for primary content. Capture the rendered page at desktop and narrow widths in both themes, as the skill requires.
