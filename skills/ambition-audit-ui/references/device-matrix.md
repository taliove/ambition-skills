# Device matrix: probe what you can reach, name what you cannot

Layout comes from the container's actual width and height, not from a guessed device name. Still, a real audit has to name the surfaces people use. Probe the environment first, build the matrix, then walk it. Use local hardware and any attached or remote devices; never assume a platform is covered because a guideline exists for it.

## Probe before planning

- **Web:** local browsers or automation (Playwright, CDP, a headed browser). Check desktop, tablet and phone widths, portrait and landscape, 200% zoom, light and dark, RTL, keyboard-only path, reduced motion.
- **iOS and iPadOS:** `xcrun simctl list devices available`, a connected device, or a remote Mac with Xcode. Note simulator image, OS version and whether a real device is reachable.
- **Android phones and tablets:** `adb devices`, `emulator -list-avds`, or a remote host. Note API level, window size class and whether a foldable or tablet image exists.
- **Desktop:** macOS and Windows window resizing, system theme, high contrast, screen reader, keyboard traversal; check what the host actually exposes.
- **Remote devices:** record the connection (SSH host, adb over network, remote desktop, device farm), the device ID and who owns it. Do not touch devices outside the authorized scope.

Output one matrix with a row per environment: platform, device or viewport, OS or browser version, input methods, baseline ID, status (`covered`, `blocked`, `not in scope`), and notes. The first priority rows are the smallest and largest widths, tablet multitasking, large text, RTL and the keyboard path.

## Web

- Widths: desktop (for example 1440 and 1024), tablet (for example 834 and 768, portrait and landscape), phone (for example 390 and 360); short and tall heights.
- Light and dark themes, 200% text zoom, long localized strings, RTL mirroring.
- Keyboard-only path: tab order, focus ring, Escape, Enter and Space, focus trap in dialogs.
- Browser chrome: address bar, safe-area insets, bottom bars that cover controls when the viewport shrinks.

## iOS phones

- Small and large screens, portrait and landscape.
- Dynamic Type through the accessibility sizes; VoiceOver labels and order; Reduce Motion.
- Safe areas: notch, Dynamic Island, home indicator, rounded corners; keyboard and toolbar overlap.
- Permission prompts, interruptions (call, notification), back navigation, swipe-back gesture.
- Haptics on a device that supports them; check the meaning and whether it can be disabled.

## iPadOS tablets

Treat iPad as its own surface, not a big phone.

- Sizes: iPad mini, 11-inch and 13-inch; portrait and landscape; full screen.
- Multitasking: Split View (one-half, one-third, two-thirds), Slide Over, Stage Manager (including resizable windows), center window, multiple windows of the same app.
- Input: touch targets of at least 44 pt, pointer and trackpad hover and secondary click, external keyboard shortcuts and focus, Apple Pencil and scribble, on-screen keyboard size and dismissal.
- Layout: window size classes, safe areas and rounded corners, content reflow when the window is resized, sidebar or split-view adaptation, no clipped or hidden controls.
- System: Dynamic Type, dark mode, Stage Manager resize transitions, multitasking interruption, orientation change without losing state.
- Check that controls remain reachable in every multitasking width and that no primary action hides behind the home indicator or keyboard.

## Android phones and tablets

- Window size classes: compact, medium, expanded; small, large and foldable devices; unfolded and folded postures.
- Multi-window and split-screen, freeform or desktop mode where the device supports it, rotation.
- TalkBack labels and order, font scale up to 200%, display size, dark theme, predictive back.
- Stylus and touch targets of at least 48 dp; system bars and gesture navigation insets.
- Tablet-specific: two-pane layouts, expanded width reflow, window resize without clipping.

## Desktop

- macOS and Windows: minimum and maximum window size, resizing, multi-pane layouts, system theme and high contrast, keyboard traversal, focus ring, menus, title bar and window controls.
- Check content reflow at large text and zoom; keep critical actions clear of the bottom edge where a resized window can cover them.

## TV and spatial (only when in scope)

Keep primary content inside the safe margins, avoid anchoring content to the head in spatial layouts, keep interactive targets apart, and check focus navigation with a remote or gaze input. If no device is available, mark the row blocked.

## When a combination is blocked

Write it in the matrix and in the report's untested items with the reason and the smallest next action. A blocked row is a gap, not a pass.
