# Usage guide

How to place Reflex Design artwork so it keeps looking like one set.

## The grid

All artwork uses one 2:1 isometric projection (the same as reflex-hs.jp):

| Axis | Screen direction |
|---|---|
| x | right-down `(1, 0.5)` |
| y | left-down `(-1, 0.5)` |
| z | up `(0, -1)` |

Only three faces of any box are visible, and each face always uses the same tone step:
**top = lightest, left-front = middle, right-front = darkest** (see `tones` in
[`tokens/palette.json`](../tokens/palette.json)). Light comes from the upper left.
If you draw a new part, use `scripts/iso.py` so the angles and shading match.

## Sizes

| Asset | Native size | Good display sizes | Smallest |
|---|---|---|---|
| Part (`svg/<category>/*.svg`) | 200 × 180 | 120 – 400 px wide | 72 px wide (labels inside the art become unreadable below ~120 px) |
| Scene (`svg/scenes/*.svg`) | 720 × 240 | 480 – 1440 px wide | 360 px wide |
| PNG | 1x and @2x | use @2x on high-density screens and in slides | — |

Scale proportionally. Don't stretch one axis — it breaks the isometric angles.

## Spacing

- Each part already includes air around it and a soft floor shadow. Treat the whole
  200 × 180 frame as the object; don't crop into the shadow.
- Between parts in a row, leave at least **16 px** (at native size) or `2 × --rx-space`.
- In cards, pad the art by at least **8 px** and use `--rx-radius-sm` (14 px) /
  `--rx-radius` (18 px) corners, like the contact sheets.
- When combining parts into your own scene, keep them at the **same scale** and on one
  floor line, and draw back-to-front (things higher on the screen first).

## Backgrounds

| Background | Use | Notes |
|---|---|---|
| White `#ffffff` / soft lavender `#f8f7fd` | Default | Best contrast for the light tones |
| Accent soft `#ece9ff` | Section bands | Fine; avoid putting `lav`-heavy parts on darker lavender than this |
| Dark `#14112b` / `#1f1a3d` | Dark mode, slides | Supported as-is: the shadow is a 9% tint and the faces carry their own outlines. See `docs/contact-security-dark.png` |
| Photos / busy patterns | Avoid | Put the art on a solid card instead |

Don't invert or recolor the artwork for dark mode. Change the page, not the drawing.

## Color roles

| Color | Token | Meaning in the art |
|---|---|---|
| Primary violet `#6d58f0` | `--rx-primary` | Main accent, labels, scan beams |
| Ink `#4f3fc9` | `--rx-tone-ink-top` | Chips and dark parts |
| Lavender tones | `--rx-tone-lav-*`, `--rx-tone-white-*` | Device bodies |
| Red `#ff4d6d` | `--rx-red` | Signals, wires, risk, alerts |
| Green `#2ee6a8` | `--rx-green` | "OK" LEDs and healthy signals |
| Night `#3b3175` | `--rx-tone-night-*` | The compromised / hacked variant only (`pcb-hacked`) |

Small LEDs act as the parts' "eyes" — keep at least one per device when you remix.

## Typography

| Use | Font | Weights |
|---|---|---|
| Headings and body (JP + EN) | Noto Sans JP | 300, 400, 500 |
| Code, labels, numbers | JetBrains Mono | 400, 500 (700 inside the artwork) |

```css
@import url("https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500&family=JetBrains+Mono:wght@400;500&display=swap");
@import url("../tokens/tokens.css");
body { font-family: var(--rx-font-sans); color: var(--rx-ui-text); background: var(--rx-ui-bg); }
code { font-family: var(--rx-font-mono); }
```

Labels inside the SVGs fall back to `ui-monospace, Menlo, Consolas` when JetBrains Mono
is not installed, so they render everywhere.

## Do

- Keep the set's palette, line weights and angles together on one page.
- Use `pcb-hacked`, `warning` and `bug` to show risk; the rest for neutral or positive states.
- Give credit (see the README) — CC BY 4.0 requires it.
- Say "adapted from" when you change the art.

## Don't

- Don't mix in other isometric styles or flat icons at the same size next to these.
- Don't rotate parts (the projection only works at the drawn angle) or flip them so text mirrors.
- Don't recolor single faces; if you need a different color scheme, change `tokens/palette.json` and regenerate the whole set.
- Don't add third-party logos to the devices.
- Don't use the Reflex name or logo as if it were part of the set ([TRADEMARKS.md](../TRADEMARKS.md)).
