# Construction Grids, Circle-First Geometry & Exact Math

Never guess SVG coordinates by hand when math gives you exact, razor-sharp, artifact-free geometry.

---

## 1. The Apple / iOS $G^2$ Continuous-Curvature Squircle

Standard `<rect rx="220">` uses circular arcs ($G^1$ continuity), causing a visible inflection "pinch" where straight sides meet curved corners. Real modern app icons use a **superellipse** ($G^2$ smooth curvature transition):

$$\left|\frac{x - c_x}{a}\right|^n + \left|\frac{y - c_y}{b}\right|^n = 1$$

- **$n = 4.0$:** Classic Piet Hein squircle (softer, fuller corners).
- **$n = 4.8\text{--}5.2$:** Modern Apple macOS / iOS continuous squircle sweet spot (`n = 5.0` is the ideal default).
- **Concentric Inner Squircle:** To build a recessed bezel, keycap, or inner glass plate with uniform border thickness `inset`, **do NOT just scale the outer squircle down uniformly** if the inset is large—reduce the half-axes $(a', b') = (a - \text{inset}, b - \text{inset})$ and slightly tighten $n$ (or use `icon_kit.py squircle --size 1024 --inset <d>`) so corner thickness stays visually even!

Generate an exact, ultra-smooth SVG `<path>` at any size and inset:

```bash
# Outer macOS/iOS app icon container (1024×1024 with 64px safe margin, n=5.0)
python3 ~/.agents/skills/icon-design/scripts/icon_kit.py squircle --size 1024 --inset 64 --n 5.0

# Concentric inner keycap / recessed plate (additional 52px inset)
python3 ~/.agents/skills/icon-design/scripts/icon_kit.py squircle --size 1024 --inset 116 --n 4.7
```

---

## 2. Master Keyline Grid & Optical Overshoot

On a `1024×1024` master canvas (or proportionally on `512×512` / `24×24`), align primary symbol silhouettes to these **optically equalized keylines** so a circle, square, and rectangle feel identical in visual weight:

| Keyline Shape | Proportion of Canvas | `1024px` Dimensions | `512px` Dimensions | `24px` UI Grid |
| --- | --- | --- | --- | --- |
| **App Squircle Container** | `87.5%` (`64px` dock margin on `1024`) | `896 × 896` | `448 × 448` | — |
| **Primary Square Keyline** | `75.0%` | `768 × 768` | `384 × 384` | `18 × 18` |
| **Primary Circle Keyline (+3.5% overshoot)** | `81.25%` diameter | `Ø 832` (`r = 416`) | `Ø 416` (`r = 208`) | `Ø 20` (`r = 10`) |
| **Vertical Rectangle Keyline** | `62.5% × 81.25%` | `640 × 832` | `320 × 416` | `15 × 20` |
| **Horizontal Rectangle Keyline** | `81.25% × 62.5%` | `832 × 640` | `416 × 320` | `20 × 15` |
| **Inner Symbol Safe Zone (inside App Squircle)** | `52%–62%` of canvas | `532–635 px` | `266–318 px` | — |

### Optical Centroid Shifts (Never Use Raw Bounding-Box Center!)
- **Right-pointing Equilateral Triangle / Play Icon:** Geometric centroid lies at `1/3` of altitude from the flat base, whereas the bounding-box center is at `1/2`. Shift right by **`+6%` to `+8%`** of the triangle's width so it feels dead-center inside a circle or squircle.
- **Upward Triangle (Vercel style):** Base carries heavy visual mass; shift upward by **`2%–3.5%`** of canvas height so it doesn't feel sunk toward the bottom.
- **Monogram Baseline Overshoot (`T3`, `O`, `S`, `3`):** Curved bowls (`O, C, G, S, 3, 6, 8, 9`) must dip **`2.5%–4%`** past flat baselines/cap-heights (`T, H, E, F, L`).

---

## 3. Circle-First Construction ("Creating Everything From Circles")

When building organic curves, arcs, birds, waves, shields, loops, or geometric letterforms, **never eyeball freehand cubic Béziers**. Instead, construct from exact circles:

### A. Harmonic Radius Ratios
Choose **one** ratio system for every radius in the mark:
- **Integer / Modular System:** `r, 2r, 3r, 4r` (cleanest for crisp tech icons like *Figma*, *Slack*, *Linear*).
- **Golden Ratio ($\phi = 1.618034$) / Fibonacci System:** `1 : 1.618 : 2.618 : 4.236` (or `5, 8, 13, 21, 34, 55, 89`) — ideal for flowing organic silhouettes, emblems, and timeless marks.
- **Root-2 ($\sqrt{2} = 1.4142$) System:** Matches diagonal `45°` inscribed/circumscribed square-circle relationships (`r_outer = r_inner × √2`).

### B. Exact Circle-to-Circle Tangent Math
Given two circles $(x_1, y_1, r_1)$ and $(x_2, y_2, r_2)$ at distance $d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$:
- **External Tangent Kiss (Smooth S-Curve Inflection):** $d = r_1 + r_2$. The exact shared tangent point is:
  $$P = \left(x_1 + \frac{r_1}{r_1 + r_2}(x_2 - x_1),\; y_1 + \frac{r_1}{r_1 + r_2}(y_2 - y_1)\right)$$
- **Internal Tangent Kiss (Crescent / Swirl / Wave):** $d = |r_1 - r_2|$ with $r_1 > r_2$. Shared tangent point lies along the ray from center 1 through center 2 at distance $r_1$.
- **Exact SVG Circular Arc Command:** Always trace circle segments using SVG `A`:
  ```xml
  <!-- Exact circular arc from (x1,y1) to (x2,y2) of radius r -->
  <path d="M x1 y1 A r r 0 large_arc_flag sweep_flag x2 y2" />
  ```
  - `large_arc_flag`: `0` for arc `< 180°`, `1` for arc `> 180°`.
  - `sweep_flag`: `1` for clockwise (in SVG Y-down coordinates), `0` for counter-clockwise.
- **Converting a `90°` Quarter-Circle to Cubic Bézier (when needed):**
  - Handle offset $\kappa r = 0.55228475 \cdot r$.
  - Place nodes strictly at `0°, 90°, 180°, 270°` extrema.

### C. Boolean Circle Subtraction Pattern (Linear Style)
To slice clean diagonal bars out of a circle with exact fillets and zero manual vertex errors:
1. Define the circle `(cx, cy, R)` inside a `<clipPath>` (or `<mask>` with white circle + black diagonal rotated `<rect rx="...">` bars).
2. Or compute exact chord intersections $x^2 + y^2 = R^2$ intersected with $y = x + c$ in Python and output clean single-path `M ... A R R ... L ... Z` geometry for maximum renderer compatibility and crisp monochrome SVG export!

---

## 4. Exact `30°` Isometric Hexagonal Lattice (Cursor / Obsidian / Dropbox)

For a regular pointy-top hexagon centered at $(C, C)$ with circumradius $R$:

Let $h_x = R \cdot \cos(30^\circ) = 0.8660254 \cdot R$ and $h_y = R \cdot \sin(30^\circ) = 0.5 \cdot R$.

| Vertex | Formula | Exact on `512×512` (`C=256, R=216`) | Exact on `1024×1024` (`C=512, R=432`) |
| --- | --- | --- | --- |
| **Center (`O`)** | `(C, C)` | `(256.00, 256.00)` | `(512.00, 512.00)` |
| **Top (`V0`)** | `(C, C - R)` | `(256.00, 40.00)` | `(512.00, 80.00)` |
| **Top-Right (`V1`)** | `(C + hx, C - hy)` | `(443.06, 148.00)` | `(886.12, 296.00)` |
| **Bottom-Right (`V2`)** | `(C + hx, C + hy)` | `(443.06, 364.00)` | `(886.12, 728.00)` |
| **Bottom (`V3`)** | `(C, C + R)` | `(256.00, 472.00)` | `(512.00, 944.00)` |
| **Bottom-Left (`V4`)** | `(C - hx, C + hy)` | `(68.94, 364.00)` | `(137.88, 728.00)` |
| **Top-Left (`V5`)** | `(C - hx, C - hy)` | `(68.94, 148.00)` | `(137.88, 296.00)` |

**Preventing Sub-Pixel Seam Hairlines Between Adjacent Polygons:**
Browsers anti-alias touching polygon edges independently, which can reveal faint `0.5px` background bleed lines along shared diagonals. Fix cleanly by:
1. Placing a solid outer-silhouette **backplate polygon** behind the facets filled with the median/darkest face tone, AND/OR
2. Letting lighter foreground planes share exact vertices over continuous darker background planes rather than splitting a continuous face unnecessarily.

---

## 5. Minimum Scale Thresholds & Responsive Optical Cuts

Every geometric feature has a hard survival floor when rasterized to `16×16` pixels:

| Feature | Safe Minimum on `512px` Canvas | Safe Minimum on `1024px` Canvas | At `16px` Render |
| --- | --- | --- | --- |
| **Negative-Space Gap / Channel** | `≥ 28px` (`5.5%`) | `≥ 56px` (`5.5%`) | `~0.9–1.0px` (stays visibly open) |
| **Primary Stroke / Bar Width** | `≥ 36px` (`7.0%`) | `≥ 72px` (`7.0%`) | `~1.1–1.2px` (stays crisp, not gray) |
| **Micro-Fillet Radius** | `6–12px` (`1.2–2.3%`) | `12–24px` (`1.2–2.3%`) | Softens corners without blurring shape |
| **Subtle Bevel Rim (App Icon)** | `1–2px` on `512px` | `2–4px` on `1024px` | Omit on `16px` favicon cut |

### Responsive Cut Strategy
- **`icon.svg` (`512` or `1024`):** Full master artwork (bevels, lighting, planar shading, micro-grain).
- **`icon-mono.svg` (`512`):** Flat `currentColor` silhouette for UI headers, footers, dark/light auto-inversion, and print.
- **`favicon.svg` (`32` or `64`):** Simplified geometry—strip fine secondary details, widen internal gaps to `≥ 8%`, remove any wordmark text, maximize foreground/background contrast.
