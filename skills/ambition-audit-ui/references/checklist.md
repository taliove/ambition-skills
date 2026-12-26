# Checklist: categories, questions and severity

Use these categories for every finding so the review index and the report can be filtered and compared. Each finding needs an evidence link and a cited principle (Apple Human Interface Guidelines, including iPadOS; Material 3 adaptive layouts; WCAG; platform conventions). Questions are prompts for observation, not a scorecard.

## Product quality categories

### Graphics

- Do images, illustrations and backgrounds scale without blurring, cropping the subject or stretching?
- Do placeholders, avatars and empty illustrations read as intentional and match the theme?
- Are meaningful images labeled for assistive technology, and decorative ones hidden from it?
- Do light and dark variants keep contrast and hierarchy?

### Iconography

- Is there one icon family with consistent stroke weight, corner radius and size?
- Does each icon read without a label, or is it paired with a text label?
- Do icon-only controls have accessible names? Do states (active, selected, disabled) change visibly?
- Do platform conventions hold (for example share, back, and overflow icons)?

### Motion

- Does every animation explain a change of state, direction or relationship rather than decorate?
- Are durations and easing consistent? Is there flicker, jank or layout jump between frames?
- Does Reduce Motion replace or shorten the animation? Do transitions respect back and forward direction?
- Are loading states honest (skeleton, spinner, progress) without blocking usable content?

### Interaction

- Does every action give immediate feedback, and is the result distinguishable from the request being accepted?
- Do loading, empty, error, success, disabled and duplicate-submit states exist and recover?
- Are cancel, back, retry and undo present where they are needed?
- Do gestures conflict with platform gestures or with each other?

### Material and depth

- Is depth and elevation used to separate surfaces consistently, and not on text or small controls?
- Do translucent or blurred surfaces keep text legible over content?
- Do corner radii, borders, shadows and nested surfaces follow one scale?

### Comprehension

- Is the language plain, consistent and specific to the domain?
- Do error messages explain the cause and the fix in user terms?
- Do empty states and onboarding explain what to do next?
- Do labels, headings and units use consistent terminology?

### Visual guidance

- Is the primary action the most visible control on the screen?
- Is the scan path obvious (most important state, then action, then detail)?
- Is secondary detail behind progressive disclosure without hiding critical controls?
- Does the interface say what is tappable without requiring trial and error?

### Visual hierarchy

- Does importance order match reading order in the current locale?
- Is grouping done with space before boxes and dividers?
- Is emphasis used sparingly, with one accent for primary action and selection?
- Do text size, weight and contrast create the hierarchy rather than decoration?

### Efficient interaction

- How many steps does the main task take, and can a repeat user do it faster?
- Are defaults sensible, are shortcuts available, and is state preserved when returning?
- Can bulk actions, undo and recent items save repeated work?
- Does the interface avoid unnecessary confirmations while keeping required ones?

### Zero-learning trigger

- Can a first-time user act correctly without instructions, onboarding or a tooltip?
- Is each control self-evident from its label, icon and position?
- Are familiar platform patterns used instead of invented ones?
- Is anything critical hidden behind an undiscoverable gesture or long press?

### Haptic feedback

- Does a meaningful action give haptic feedback on devices that support it, and does the pattern match the meaning?
- Can haptics be disabled, and do they respect system settings?
- Are haptics absent where they would surprise or distract (typing, scrolling, background events)?
- On platforms without haptics, is the feedback carried by visual and sound cues instead?

### Elasticity

- Do spring, bounce, overscroll and resize behaviors feel stable, and can an interrupted animation settle?
- Does the layout reflow when the window, split view or Stage Manager width changes, without clipping or jumping?
- Does content grow with text size and long strings instead of truncating critical information?
- Are transitions interruptible and reversible?

## Cross-cutting checks

### Accessibility

- Body text contrast at least 4.5:1; large text and UI components at least 3:1.
- Touch targets at least 44 pt on iOS and iPadOS, 48 dp on Android, and 24 px on web (WCAG 2.2 minimum), with comfortable separation.
- Screen reader labels, roles, values and reading order; focus visible and logical; keyboard path complete.
- Text scaling up to 200% without loss of content or function; Reduce Motion respected; captions for media.

### Latency and perceived performance

- Time to first visible feedback and time to usable result recorded separately.
- Loading indicators appear before the user doubts the tap; long operations can be cancelled.
- No blocking spinner where partial content could be shown.

### States

- Loading, empty, error, success, offline, permission denied, duplicate submit, retry.
- Every state has a clear next action and returns to a known state.

### Localization and direction

- Long translated strings, dates, numbers, units and currencies.
- Right-to-left mirroring without flipping photos, logos, numerals or universal symbols.

### Safe areas and system chrome

- Notches, Dynamic Island, home indicator, rounded corners, toolbars, browser bars, window controls.
- No critical control at the bottom edge where a resized window or keyboard can cover it.

### Keyboard and focus

- Tab order matches visual order; focus ring visible; Escape closes; Enter and Space activate.
- Modals trap focus and return it; shortcuts are discoverable.

### Tablet and adaptive layout

- Split View, Slide Over, Stage Manager, freeform and multi-window reflow; orientation change keeps state.
- Pointer and trackpad hover and secondary click; external keyboard shortcuts; stylus and scribble.
- Window size classes and two-pane layouts adapt without losing controls or context.

## Severity and confidence

- **Blocker:** the task cannot be completed, data is lost, or the screen is stuck.
- **High:** a primary flow is significantly slower, confusing, inaccessible or inconsistent with the platform.
- **Medium:** a real friction or guideline deviation with a workaround.
- **Low:** polish, consistency or minor deviation.
- **Confidence:** high, medium or low, based on how much evidence supports the finding. A low-confidence finding stays in the index with its evidence, not in the headline count.
