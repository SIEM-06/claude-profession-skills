# UI recipes by engine

Working starting points for the two primitives almost every game needs: a resource bar with a damage catch-up layer, and a button with a full state matrix. Adapt names and token imports to the project. Each recipe reads colours from the token file described in the art director's templates.

## The catch-up bar, in words

Two fills share one track. The front fill jumps to the new value at once. The back fill (lighter, or `stateDanger` at reduced opacity) waits about 0.4 s, then slides down to the front value over about 0.3 s. On healing, the order flips: the back fill (in `stateSuccess`) jumps up and the front catches up. Thresholds change the front colour and add a non-colour cue (pulse, icon), so the state reads without colour.

## Web: framework-free TypeScript logic (works with Canvas, Phaser, Pixi or DOM)

The state machine is separate from drawing, so the same logic drives a canvas HUD or a DOM element.

```ts
// src/ui/resourceBar.ts
import { color } from "../config/artTokens";

export interface BarState {
  max: number;
  front: number;    // shown immediately on damage
  back: number;     // catch-up layer (on heal: the target)
  hold: number;     // seconds before anything slides
  healing: boolean;
}

export const CATCHUP_DELAY = 0.4;  // s, tweak
export const CATCHUP_SPEED = 2.5;  // fraction of max per second, tweak

export function createBar(max: number): BarState {
  return { max, front: max, back: max, hold: 0, healing: false };
}

export function setValue(bar: BarState, value: number): void {
  const v = Math.max(0, Math.min(bar.max, value));
  if (v < bar.front) {
    bar.front = v;          // damage: front drops now, back waits then slides down
    bar.healing = false;
  } else {
    bar.back = v;           // heal: back jumps up, front waits then slides up
    bar.healing = true;
  }
  bar.hold = CATCHUP_DELAY;
}

export function updateBar(bar: BarState, dt: number): void {
  dt = Math.min(dt, 0.1);   // clamp after tab switches
  const step = CATCHUP_SPEED * bar.max * dt;
  if (bar.hold > 0) { bar.hold -= dt; return; }
  if (bar.healing && bar.front < bar.back) bar.front = Math.min(bar.back, bar.front + step);
  else if (!bar.healing && bar.back > bar.front) bar.back = Math.max(bar.front, bar.back - step);
}

export function frontColor(bar: BarState): string {
  const f = bar.front / bar.max;
  return f <= 0.25 ? color.stateDanger : f <= 0.5 ? color.stateWarning : color.stateSuccess;
}

/** Canvas 2D drawing; call after updateBar each frame. `time` in seconds. */
export function drawBar(ctx: CanvasRenderingContext2D, bar: BarState,
                        x: number, y: number, w: number, h: number, time: number): void {
  ctx.fillStyle = color.bgElevated;
  ctx.fillRect(x, y, w, h);
  ctx.fillStyle = bar.healing ? color.stateSuccess : color.stateDanger;
  ctx.globalAlpha = 0.55;
  ctx.fillRect(x, y, (w * bar.back) / bar.max, h);
  ctx.globalAlpha = 1;
  if (bar.front / bar.max <= 0.25) ctx.globalAlpha = 0.75 + 0.25 * Math.sin(time * 8); // pulse = non-colour cue
  ctx.fillStyle = frontColor(bar);
  ctx.fillRect(x, y, (w * bar.front) / bar.max, h);
  ctx.globalAlpha = 1;
  ctx.strokeStyle = color.surfaceBorder;
  ctx.lineWidth = 2;
  ctx.strokeRect(x + 1, y + 1, w - 2, h - 2);
}
```

For pixel-art games, round `x`, `y`, `w * fraction` to whole base pixels before drawing, or the bar edge shimmers.

## Web: DOM button with every state (CSS)

```css
/* src/styles/ui.css — requires art-tokens.css */
.game-btn {
  font: 600 1.125rem/1 var(--font-body);
  color: var(--text-primary);
  background: var(--bg-elevated);
  border: 2px solid var(--surface-border);
  border-radius: var(--radius-md);
  padding: var(--space-sm) var(--space-lg);
  min-height: 44px;
  cursor: pointer;
  transition: transform var(--motion-hover) var(--ease-out),
              background-color var(--motion-hover) var(--ease-out),
              border-color var(--motion-hover) var(--ease-out);
}
.game-btn:hover { transform: translateY(-2px); border-color: var(--accent-primary); }
.game-btn:active { transform: translateY(1px); transition-duration: var(--motion-press); }
.game-btn:focus { outline: none; }
.game-btn:focus-visible {
  outline: 3px solid var(--focus-ring);
  outline-offset: 3px;
}
.game-btn[aria-pressed="true"], .game-btn.is-selected {
  background: color-mix(in srgb, var(--accent-primary) 22%, var(--bg-elevated));
  border-color: var(--accent-primary);
}
.game-btn:disabled, .game-btn[aria-disabled="true"] {
  color: var(--text-muted);
  border-style: dashed;
  cursor: not-allowed;
  transform: none;
}
.game-btn.is-error { border-color: var(--state-danger); animation: btn-shake 180ms; }
@keyframes btn-shake { 25% { translate: -3px 0; } 75% { translate: 3px 0; } }

.tabular { font-family: var(--font-numbers); font-variant-numeric: tabular-nums; }

/* Overlays: only content catches the pointer */
.hud-layer { position: fixed; inset: 0; pointer-events: none; }
.hud-layer > * { pointer-events: auto; }

/* Custom scrollbar so no browser default shows */
.game-scroll { scrollbar-color: var(--surface-border) transparent; scrollbar-width: thin; }
```

Use `aria-disabled="true"` instead of `disabled` when the control must stay focusable to explain why it is unavailable.

Gamepad in the browser: poll `navigator.getGamepads()` once per frame, map the d-pad and left stick (with a dead zone of about 0.5 and a repeat delay of about 250 ms) to moving focus between elements with a `data-nav` order, and A (button 0) to `click()`.

## Godot 4: resource bar and focus

```gdscript
# res://ui/resource_bar.gd
class_name ResourceBar
extends Control

@export var max_value := 100.0
@export var catchup_delay := 0.4
@export var catchup_speed := 2.5  # fraction of max per second

var front := 100.0
var back := 100.0
var _hold := 0.0
var _healing := false


func _ready() -> void:
	front = max_value
	back = max_value
	custom_minimum_size = Vector2(240, 20)


func set_value(v: float) -> void:
	v = clampf(v, 0.0, max_value)
	if v < front:
		front = v
		_healing = false
	else:
		back = v
		_healing = true
	_hold = catchup_delay
	queue_redraw()


func _process(delta: float) -> void:
	var step := catchup_speed * max_value * minf(delta, 0.1)
	if _hold > 0.0:
		_hold -= delta
	elif _healing and front < back:
		front = minf(back, front + step)
	elif not _healing and back > front:
		back = maxf(front, back - step)
	queue_redraw()  # also drives the low-health pulse


func _draw() -> void:
	var r := Rect2(Vector2.ZERO, size)
	draw_rect(r, ArtTokens.BG_ELEVATED)
	var back_col := ArtTokens.STATE_SUCCESS if _healing else ArtTokens.STATE_DANGER
	back_col.a = 0.55
	draw_rect(Rect2(r.position, Vector2(size.x * back / max_value, size.y)), back_col)
	var f := front / max_value
	var col := ArtTokens.STATE_SUCCESS
	if f <= 0.25:
		col = ArtTokens.STATE_DANGER
		col.a = 0.75 + 0.25 * sin(Time.get_ticks_msec() / 1000.0 * 8.0)
	elif f <= 0.5:
		col = ArtTokens.STATE_WARNING
	draw_rect(Rect2(r.position, Vector2(size.x * f, size.y)), col)
	draw_rect(r, ArtTokens.SURFACE_BORDER, false, 2.0)
```

Focus and navigation in Godot:

- Give every menu a first focus in `_ready()`: `$StartButton.grab_focus()`. Without it, a gamepad player cannot start.
- Containers (`VBoxContainer`, `GridContainer`) give sensible neighbours automatically; set `focus_neighbor_*` only where the automatic guess is wrong.
- Style `focus` as its own `StyleBox` in the Theme (for example a `StyleBoxFlat` with `FOCUS_RING` border), separate from `hover`.
- Back: handle `ui_cancel` in `_unhandled_input` and call `get_viewport().set_input_as_handled()`.
- Pause: `get_tree().paused = true`, and set the pause menu's `process_mode` to `PROCESS_MODE_WHEN_PAUSED` (or `ALWAYS`).
- HUD on top of a 3D or 2D world: put it under a `CanvasLayer`. Set `mouse_filter = MOUSE_FILTER_IGNORE` on containers that only lay out, so clicks reach the world.

## Unity: UI Toolkit (Unity 6)

USS states map directly to pseudo-classes:

```css
/* Assets/UI/game.uss — import art-tokens.uss first */
.game-btn {
    color: var(--text-primary);
    background-color: var(--bg-elevated);
    border-width: 2px;
    border-color: var(--surface-border);
    border-radius: 8px;
    min-height: 44px;
    padding: 8px 24px;
    transition-property: translate, border-color;
    transition-duration: 0.1s;
}
.game-btn:hover { translate: 0 -2px; border-color: var(--accent-primary); }
.game-btn:active { translate: 0 1px; }
.game-btn:focus { border-color: var(--focus-ring); border-width: 3px; }
.game-btn:disabled { color: var(--text-muted); opacity: 0.7; }
.tabular { -unity-font-definition: url("project://database/Assets/Fonts/Mono.asset"); }
```

```csharp
// Assets/Scripts/UI/ResourceBar.cs — drives two VisualElements' widths
using UnityEngine;
using UnityEngine.UIElements;

public class ResourceBar
{
    public float Max = 100f, CatchupDelay = 0.4f, CatchupSpeed = 2.5f;
    float front = 100f, back = 100f, hold;
    bool healing;
    readonly VisualElement frontEl, backEl;

    public ResourceBar(VisualElement root)
    {
        frontEl = root.Q<VisualElement>("front");
        backEl = root.Q<VisualElement>("back");
    }

    public void SetValue(float v)
    {
        v = Mathf.Clamp(v, 0f, Max);
        if (v < front) { front = v; healing = false; }
        else { back = v; healing = true; }
        hold = CatchupDelay;
    }

    // Call from a MonoBehaviour's Update with Time.unscaledDeltaTime, so the bar still moves during hit-stop.
    public void Tick(float dt)
    {
        float step = CatchupSpeed * Max * Mathf.Min(dt, 0.1f);
        if (hold > 0f) hold -= dt;
        else if (healing && front < back) front = Mathf.Min(back, front + step);
        else if (!healing && back > front) back = Mathf.Max(front, back - step);

        frontEl.style.width = Length.Percent(100f * front / Max);
        backEl.style.width = Length.Percent(100f * back / Max);
        float f = front / Max;
        frontEl.style.backgroundColor = f <= 0.25f ? ArtTokens.StateDanger
                                      : f <= 0.5f ? ArtTokens.StateWarning : ArtTokens.StateSuccess;
        backEl.style.backgroundColor = healing ? ArtTokens.StateSuccess : ArtTokens.StateDanger;
    }
}
```

For uGUI instead: two `Image` components with `Image.Type = Filled`, driving `fillAmount`; `Selectable` navigation set to Automatic or Explicit; `EventSystem.SetSelectedGameObject` for first focus.

## Damage numbers (any engine)

- Spawn from a pool (20 to 40 objects), never instantiate per hit.
- Rise 30 to 60 px over 0.6 to 0.9 s with ease-out, fade in the last third, small random horizontal offset so stacked hits do not overlap.
- Mono font, outline or shadow in `shadowTint` for legibility over the world.
- Critical hits: larger, `accentPrimary`, a quick scale punch (1.0 to 1.3 to 1.0 in 120 ms).
- Offer a setting to turn them off.
