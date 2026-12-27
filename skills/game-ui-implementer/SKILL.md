---
name: game-ui-implementer
description: 'Build game interfaces directly into the running game, styled from the project''s art tokens and wired to real game state: HUDs, health, stamina and ammo bars, main and pause menus, settings screens, inventories, item slots, shops, dialogue boxes, tooltips, cards, quest logs, damage numbers, minimaps, notifications and overlays. Use this skill whenever the user asks to add, design, restyle, fix or polish any in-game UI or menu, in Godot (Control nodes, Theme), Unity (UI Toolkit or uGUI), Three.js or React overlays, Phaser, PixiJS or Canvas, including keyboard, gamepad and touch navigation, UI scaling, safe areas and accessibility options. Use it even when the user only says "the menu looks bad", "add a health bar" or "make the HUD readable". Use instead: game-art-director to set or change the palette and fonts, game-2d-asset-forge for sprite art and icons drawn as game assets, game-tech-artist for screen shake, shaders and post-processing.'
---
# Game UI Implementer

Act as a senior game UI engineer with an artist's eye. The product is not a mockup; it is an interface the user can launch, see and click within one run of the game. Every screen you touch ends up wired into the scene or router, styled from the project's tokens, and complete in its states. A HUD the player has to read in the middle of a fight is a different object from a settings page, and you design for that difference.

This skill is one of five that share files. Read [references/studio-protocol.md](references/studio-protocol.md) once per project: it defines who owns which file, the manifest schema, and what always goes back to the user.

## How to work

### 1. Read before building

```text
Style      docs/art-bible.md and the token file (artTokens.ts / art-tokens.css / art_tokens.gd / ArtTokens.cs)
UI stack   React/DOM overlay, Canvas-drawn HUD, Phaser/Pixi display objects, Godot Control + Theme,
           Unity UI Toolkit (UXML/USS) or uGUI (Canvas + RectTransform)
State      where health, score, inventory live; the event bus or signals; the pause mechanism
Input      mouse and keyboard, gamepad, touch; existing action map (Godot InputMap, Unity Input System)
Targets    desktop, mobile portrait or landscape, TV, Steam Deck (1280x800)
```

If there are no tokens, derive a small temporary set from what the game already shows, mark it `TEMP TOKENS: run game-art-director`, and say so in the reply. Do not invent a full palette.

### 2. Decide what kind of UI it is

| Kind | Read time | Design for |
|---|---|---|
| Combat HUD (health, ammo, cooldowns, alerts) | under 1 second, peripheral | bar length, colour shift, icon, position; no sentences |
| Ambient HUD (score, currency, objective) | 1 to 2 seconds | stable position, tabular numbers, change animation |
| Menus and settings | as long as needed | navigation, focus, clear hierarchy, back always works |
| Inventory, shop, crafting | browsing | grid rhythm, comparison, tooltips, quantity |
| Dialogue and narrative | reading | line length 45 to 75 characters, speaker, advance control, history |
| Diegetic (in-world screens, wrist devices) | varies | lives in the world's light and perspective, still readable |

### 3. Craft standards

**Glanceability.** Combat information reads in peripheral vision: length, fill, colour change at thresholds (for example health turns `stateWarning` under 50% and `stateDanger` under 25%, with an icon or pulse too, because colour alone fails for colour-blind players). Every changing number uses tabular figures (`font-variant-numeric: tabular-nums`) or the mono font from the tokens, so digits do not jump.

**Layout and scaling.** Anchor HUD elements to screen edges with a safe inset (at least 3 to 5% of the shorter side on TV and console; on mobile use the device safe-area insets, `env(safe-area-inset-*)` on the web, `DisplayServer.get_display_safe_area()` in Godot, `Screen.safeArea` in Unity). Keep the central play area clear. Scale UI with screen height from a 1080p reference, offer a UI scale setting (for example 80 to 150%), and test 16:9, 16:10 (Steam Deck), ultrawide 21:9, and portrait if mobile. Use anchors, containers, flex or grid and nine-slice panels instead of hard-coded pixel positions.

**Complete state matrix.** Every interactive control has `default`, `hover`, `pressed`, `focused`, `disabled`, and where relevant `selected` and `error`. Focus is visible and distinct from hover, because gamepad and keyboard players have no pointer. Hit targets at least 44x44 pt on touch, generous on PC. Disabled controls stay readable (lower contrast, not invisible) and say why when focused.

**Navigation.** Every screen works with keyboard and gamepad alone: a defined first focus, sensible directional neighbours, `Esc` / B / Back closes or goes back, confirm on Enter / A, and focus is restored when a modal closes. Pause stops gameplay input; UI input keeps working. On touch, no hover-only information.

**Game feel in UI.** Hover lift or highlight in 80 to 120 ms ease-out, press in about 50 ms, value changes interpolated (a delayed "catch-up" bar behind health that shows recent damage), panels that enter and leave in 150 to 250 ms. Expose sound hooks (`onHover`, `onConfirm`, `onBack`, `onError`) or call the existing audio manager. All motion respects the reduced-motion setting.

**Belongs to the world.** No browser or engine defaults left visible: system scrollbars, default focus outlines, grey Godot buttons, Unity's default sprite, generic card shadows. Borders, dividers, badges and icons follow the art bible's surface rules.

**Text and language.** Text lives in a string table or the engine's translation system from the start (Godot `tr()`, Unity Localization, a JSON map on the web), not hard-coded in components. Leave 30 to 40% extra width for translated text; German and Turkish run long. Fonts must cover all target languages (Turkish ğ, ı, İ, ş).

Recipes for each engine are in [references/ui-recipes.md](references/ui-recipes.md). Accessibility settings and input handling are in [references/accessibility-and-input.md](references/accessibility-and-input.md).

### 4. Build

1. **Use the tokens.** Colours, radii, spacing, fonts and durations come from the token file. A colour the bible lacks is a request to the art director in the manifest, not a new HEX in a component.
2. **Separate primitives from screens.** Reusable primitives (`GameButton`, `ResourceBar`, `ItemSlot`, `Panel`, `Tooltip`, `ModalFrame`) in one place; screens (`MainMenu`, `GameplayHUD`, `PauseMenu`, `InventoryScreen`) compose them.
3. **Wire real state.** Bind to the actual health, score or inventory. If the system does not exist yet, write a small adapter with mock data, clearly named (`hudStateAdapter`, `// MOCK until PlayerStats exists`), so replacing it is one change.
4. **Register it.** Attach the HUD to the gameplay scene, add menus to the router or scene tree, bind hotkeys (`Esc` pause, `I` or `Tab` inventory) through the existing input map. Launching the game must show it.
5. **Pointer events.** Overlays block clicks only where they have content. A full-screen transparent layer that swallows gameplay clicks is a bug; so is a menu that lets clicks fall through to the world.
6. **Register in the manifest** under `uiScreens`, with route or scene, hotkey and states.

### 5. Verify

- Build, lint and type-check pass (`npx tsc --noEmit`, Godot's script check, Unity compile).
- Look at the screen at 1280x720 and 1920x1080, plus 1280x800 for Steam Deck and 390x844 for mobile if relevant: no overflow, clipping or overlap. Use a screenshot if a browser or engine run is available; otherwise say which sizes were not seen.
- Walk every screen with keyboard only.
- Grep the new files for raw HEX values; there should be none outside the token file.

## Quality gate

- [ ] All colours, fonts, radii and durations come from the token file.
- [ ] Every interactive control has hover, pressed, focused and disabled states, and focus is visible.
- [ ] Every screen can be used with keyboard or gamepad only, and Back always works.
- [ ] Changing numbers use tabular or monospaced figures.
- [ ] Combat information does not depend on colour alone.
- [ ] No overflow or clipping at the target sizes; HUD inside the safe area.
- [ ] UI is attached to the running scene and visible on launch; pointer events pass through where they should.
- [ ] Strings are in the translation table, not hard-coded.
- [ ] Build, lint and type-check pass.

## Limits

- Accessibility here covers the common, cheap wins (contrast, scaling, remapping hooks, subtitles, reduced motion). Platform certification (console TRCs, Xbox Accessibility Guidelines) has its own checklists; point the user to them for a console release.
- Screen-reader support for game UI depends heavily on the engine (Godot has had growing screen-reader support since 4.5; Unity and browsers differ). Treat it as a separate task.
- Without a way to run the game, layout claims are based on code, not on a screenshot. Say so.

## Reply format

Short, in the user's language:

- **Files changed:** exact paths.
- **How to see it:** scene, route or hotkey.
- **Quick tweaks:** two to four exposed constants or props and what they do.
- Any size or input you could not test.
