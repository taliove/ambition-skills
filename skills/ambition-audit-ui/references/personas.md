# Personas: replay the product as different real users

Each persona is a lens and a task script, not a costume. Change what the persona tries, what it notices and how it judges; do not change the product, the baseline or the data. Every persona reports only observations backed by evidence: step, screenshot, log line, timing. Preferences are not findings until they are tied to a principle and an observed consequence.

## The six personas

### Novice (first-time user)

- **Mission:** finish the core task without reading documentation or asking for help.
- **Script:** open the product cold, find the primary action, complete the main task, recover from one wrong choice.
- **Lens:** first feedback, wording, empty states, error messages, does the screen say what to do next, is anything hidden behind a gesture or an unlabeled icon.
- **Failure signals:** unclear primary action, jargon, a dead end, a required step the interface never mentions, a success state that never appears.

### Proficient user (daily user)

- **Mission:** do the same task again quickly and efficiently.
- **Script:** repeat the task, use the keyboard or shortcuts, batch or bulk actions, leave and return to the screen.
- **Lens:** steps to complete, focus order, state preservation, duplicate work, shortcuts, undo, efficiency at the speed of someone who already knows the product.
- **Failure signals:** state lost on return, focus jumping, repeated entry, no shortcut path, slow confirmation.

### Expert

- **Mission:** test boundaries, failure recovery and consistency.
- **Script:** boundary values, invalid input, interrupted network, permission denial, back navigation, unusual data, two windows or two tabs at once.
- **Lens:** predictability, platform conventions, consistency across screens, recoverability, whether errors explain the cause and the fix.
- **Failure signals:** silent failure, inconsistent behavior between platforms, unrecoverable state, error text that blames the user.

### Child

- **Mission:** explore by tapping without reading.
- **Script:** tap the biggest, brightest and most tempting controls; tap rapidly; tap twice; try to go back; try to leave the screen.
- **Lens:** icon comprehension, touch target size, accidental triggers, animation feedback, whether anything dangerous or irreversible happens on a stray tap, whether there is always a way back.
- **Failure signals:** an icon only an adult can decode, destructive action without confirmation, tiny targets, animation that confuses the result, a trap with no visible exit.

### Real user (the actual target customer)

- **Mission:** complete the domain task with realistic data and their own vocabulary.
- **Script:** the customer's real workflow with plausible names, amounts, dates and units; include a realistic failure and a retry.
- **Lens:** does the product match the customer's mental model, are domain terms right, is the value visible, would they trust it.
- **Failure signals:** wrong terminology, data that does not match the domain, missing context, a step that assumes knowledge the customer does not have.

### Accessibility user

- **Mission:** complete the same tasks with assistive technology and adjusted settings.
- **Script:** screen reader (VoiceOver, TalkBack, Narrator), 200% text size, high contrast, reduced motion, keyboard-only, switch control, captions for media.
- **Lens:** labels and reading order, focus visibility, target size, contrast, text scaling without clipping, motion preference, captions.
- **Failure signals:** unlabeled control, focus order that skips content, clipped text at large size, contrast below 4.5:1 for body text, animation that ignores Reduce Motion.

## Independent critic

The critic does not produce findings. A fresh critic agent receives the evidence and the cited standards but not the author's conclusion. It validates each finding, merges duplicates, rejects false positives, assigns severity and confidence, and drops anything without evidence or a cited principle. Use a new critic for the post-fix comparison so the reviewer is not anchored on the original verdict.

## Evidence rules

- Record what happened, not what you think a user would feel.
- Attach the baseline ID, platform, device or viewport, screenshot and click-log step to every observation.
- Keep measured observations separate from aesthetic opinions. A preference becomes a finding only with a cited standard and an observed consequence.
- State the untested personas or scripts explicitly in the report.
