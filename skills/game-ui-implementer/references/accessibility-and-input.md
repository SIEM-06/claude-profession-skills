# Accessibility and input

Most game accessibility is cheap if it is planned from the first screen and expensive if added at the end. This file lists the wins worth building by default, how to wire input so every screen works without a mouse, and where to look for the full guidelines.

Free, detailed references written by practitioners: the Game Accessibility Guidelines (gameaccessibilityguidelines.com), the Xbox Accessibility Guidelines (learn.microsoft.com), and AbleGamers' "Includification". Not opened while writing this file; use them for a full audit.

## Build by default

| Setting or behaviour | Why | Notes |
|---|---|---|
| UI scale (80 to 150%) | small screens, TV distance, low vision | scale from a 1080p reference; re-check layouts at the extremes |
| Subtitles on by default, with size, background and speaker name | deaf and hard-of-hearing players, noisy rooms, non-native speakers | background panel at 50 to 75% opacity; at most two lines, about 40 characters per line |
| Remappable controls | motor disabilities, left-handed players, broken keys | store bindings by action, not by key; show the current binding in prompts |
| Hold-to-toggle options | players who cannot hold a button | for sprint, aim, crouch, charge |
| Reduced motion | motion sensitivity, vestibular disorders | turns off screen shake, camera bob, UI bounce; coordinate with game-tech-artist's `reducedMotion` flag |
| Flash reduction | photosensitive epilepsy | no full-screen flashes faster than 3 per second; limit large red flashes |
| Colour-independent cues | colour vision deficiency (about 8% of men) | icon, shape or pattern alongside colour for team, rarity, danger |
| Text contrast 4.5:1 | low vision, bright rooms | from the art bible; text over the world gets a backing or outline |
| Pause anywhere (single-player) | interruptions, fatigue, care duties | |
| Difficulty or assist options | many reasons | separate options (damage taken, timing windows, aim assist) beat a single slider |

A settings screen with these, grouped as Display, Audio, Controls, Accessibility, is a better default than a long single list.

## Input architecture

Bind actions, not keys. Every engine has this built in:

- **Godot:** Project Settings > Input Map. Use `Input.is_action_pressed("jump")`, never `KEY_SPACE` in gameplay code. UI navigation already uses `ui_up`, `ui_down`, `ui_left`, `ui_right`, `ui_accept`, `ui_cancel`; add gamepad events to them. For remapping at runtime, edit `InputMap` and save the bindings to `user://`.
- **Unity:** the Input System package with an Input Actions asset; separate `Gameplay` and `UI` action maps, enable `UI` and disable `Gameplay` while a menu is open. `PerformInteractiveRebinding()` handles rebinding; save with `SaveBindingOverridesAsJson()`.
- **Web:** a small action map object (`{ jump: ["Space", "gamepad:0"] }`), keyboard through `KeyboardEvent.code` (layout-independent), gamepad through `navigator.getGamepads()` polled each frame.

Input prompts follow the last device used: show keyboard glyphs after a key press, gamepad glyphs after a button press, and switch without a settings change. Many free prompt icon sets exist; check each set's licence before shipping and record it in the manifest.

## Focus rules for menus

1. Every screen has a defined first focus when opened.
2. Directional movement goes to the nearest control in that direction; wrapping in lists is fine, wrapping across a whole grid usually confuses.
3. The back action always works and goes one level up; on the top-level pause menu it resumes.
4. Opening a modal traps focus inside it; closing it returns focus to the control that opened it.
5. Focus is never on an invisible or disabled-and-unexplained control.
6. Scroll containers scroll to keep the focused element visible.
7. Mouse hover and keyboard focus may differ; when the mouse moves, hover wins visually, and when a direction is pressed, focus wins.

## Safe areas

- **TV and console:** keep critical UI inside an inset of about 5% on each side unless the platform reports its own safe area or offers user calibration.
- **Mobile:** use the device's reported safe area (notches, rounded corners, home indicator). Web: `padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)` with `<meta name="viewport" content="viewport-fit=cover">`. Godot: `DisplayServer.get_display_safe_area()`. Unity: `Screen.safeArea`.
- **Steam Deck:** 1280x800 (16:10); text at 1080p sizes becomes small, so test the UI scale setting there.

## Text that will be translated

- All player-facing strings in a table from day one, keyed by id (`menu.start`, `hud.ammo`), with plurals handled by the translation system.
- Leave 30 to 40% extra space; avoid fixed-width buttons that just fit English.
- Do not build sentences from fragments (`"You found " + count + " " + item`); word order differs between languages. Use whole templates with placeholders.
- Turkish needs locale-aware case conversion: uppercase of `i` is `İ`, lowercase of `I` is `ı`. Use the engine's locale-aware functions, not ASCII uppercasing, for titles and buttons in capitals.
