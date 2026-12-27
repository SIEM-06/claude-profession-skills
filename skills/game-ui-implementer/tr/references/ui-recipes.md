# Motora göre arayüz tarifleri

Neredeyse her oyunun ihtiyaç duyduğu iki temel bileşen için çalışan başlangıç noktaları: hasar yetişme katmanlı bir kaynak barı ve eksiksiz durum matrisine sahip bir buton. Adları ve token import'larını projeye göre uyarla. Her tarif renkleri, sanat yönetmeninin şablonlarında tarif edilen token dosyasından okur.

## Yetişme barı, kelimelerle

İki dolgu tek bir izi paylaşır. Öndeki dolgu yeni değere anında atlar. Arkadaki dolgu (daha açık ya da düşük opaklıkta `stateDanger`) yaklaşık 0.4 sn bekler, sonra yaklaşık 0.3 sn içinde öndeki değere kayar. İyileşmede sıra tersine döner: arkadaki dolgu (`stateSuccess` renginde) yukarı atlar ve öndeki ona yetişir. Eşikler öndeki rengi değiştirir ve renkten bağımsız bir işaret (nabız efekti, ikon) ekler, böylece durum renk olmadan da okunur.

## Web: framework'süz TypeScript mantığı (Canvas, Phaser, Pixi veya DOM ile çalışır)

Durum makinesi çizimden ayrıdır, böylece aynı mantık bir canvas HUD'unu da bir DOM öğesini de yönetir.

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

Pixel art oyunlarda, çizmeden önce `x`, `y`, `w * fraction` değerlerini tam taban piksellerine yuvarla, yoksa barın kenarı titrer.

## Web: her duruma sahip DOM butonu (CSS)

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

Kontrolün, neden kullanılamadığını açıklamak için focus alabilir kalması gerekiyorsa `disabled` yerine `aria-disabled="true"` kullan.

Tarayıcıda gamepad: `navigator.getGamepads()` fonksiyonunu kare başına bir kez yokla, d-pad'i ve sol analog çubuğu (yaklaşık 0.5'lik bir ölü bölge ve yaklaşık 250 ms'lik bir tekrar gecikmesiyle) `data-nav` sırasına sahip öğeler arasında focus taşımaya, A'yı (button 0) da `click()` çağrısına eşle.

## Godot 4: kaynak barı ve focus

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

Godot'da focus ve gezinme:

- Her menüye `_ready()` içinde bir ilk focus ver: `$StartButton.grab_focus()`. Bu olmadan gamepad oyuncusu oyunu başlatamaz.
- Container'lar (`VBoxContainer`, `GridContainer`) mantıklı komşuları otomatik olarak verir; `focus_neighbor_*` değerlerini yalnızca otomatik tahminin yanlış olduğu yerlerde ayarla.
- `focus` durumunu Theme içinde `hover`'dan ayrı, kendine ait bir `StyleBox` olarak stillendir (örneğin kenarlığı `FOCUS_RING` olan bir `StyleBoxFlat`).
- Geri: `ui_cancel` olayını `_unhandled_input` içinde yakala ve `get_viewport().set_input_as_handled()` çağır.
- Duraklatma: `get_tree().paused = true`, ve duraklatma menüsünün `process_mode` değerini `PROCESS_MODE_WHEN_PAUSED` (ya da `ALWAYS`) yap.
- 3D ya da 2D bir dünyanın üzerindeki HUD: onu bir `CanvasLayer` altına koy. Yalnızca yerleşim yapan container'larda `mouse_filter = MOUSE_FILTER_IGNORE` ayarla, böylece tıklamalar dünyaya ulaşır.

## Unity: UI Toolkit (Unity 6)

USS durumları doğrudan pseudo-class'lara karşılık gelir:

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

Bunun yerine uGUI için: `Image.Type = Filled` olan iki `Image` bileşeni, `fillAmount` değerini sürerek; `Selectable` gezinmesi Automatic ya da Explicit olarak ayarlı; ilk focus için `EventSystem.SetSelectedGameObject`.

## Hasar sayıları (her motor)

- Bir havuzdan (20 ila 40 nesne) oluştur, asla her vuruşta yeni nesne oluşturma.
- 0.6 ila 0.9 sn içinde ease-out ile 30 ila 60 px yüksel, son üçte birlik kısımda soluklaş, üst üste gelen vuruşlar çakışmasın diye küçük rastgele bir yatay kayma ekle.
- Mono font, dünyanın üzerinde okunabilirlik için `shadowTint` renginde dış çizgi ya da gölge.
- Kritik vuruşlar: daha büyük, `accentPrimary` renginde, hızlı bir ölçek vuruşuyla (120 ms içinde 1.0'dan 1.3'e ve tekrar 1.0'a).
- Bunları kapatmak için bir ayar sun.
