---
name: icon-design
description: >-
  Architects and produces world-class brand marks, app icons, favicons, and custom
  geometric SVG icons using circle-first construction, continuous-curvature superellipses,
  isometric planar geometry, optical compensation, tactile lighting, and multi-scale
  visual proofing. Use whenever designing, generating, refining, or critiquing an app icon,
  logo mark, symbol, monogram, favicon, or custom vector glyph.
---

# Icon Design

Design icons the way master identity and systems designers do: **one unmistakable idea, built from mathematical primitives, refined by optical craft, and proven at 16px before shipping.**

Never generate generic "AI icon slop" (cliché sparkles, glowing brains, random gradients, jagged freehand paths, or unaligned polygons). Every vertex, arc, fillet, shadow, and negative-space channel must exist for a structural or optical reason.

## Reference Library (Progressive Disclosure)

Load only what the current brief needs:

- **[references/vocabulary.md](./references/vocabulary.md)** — Master icon-design vocabulary: Bézier extrema, $G^2$ continuous curvature, optical overshoot, centroid centering, ink traps, figure-ground closure, tangents, planar value stepping, specular rim lighting, and visual mass.
- **[references/archetypes-and-references.md](./references/archetypes-and-references.md)** — The 8 Icon Archetypes with exact anatomy breakdowns of iconic marks: **Linear, Cursor, Raycast, T3, Vercel, Figma, Supabase, OpenAI, Stripe, Notion, Slack, Airbnb, Framer, Obsidian, Ghostty, Apple macOS/iOS, Paul Rand, and Susan Kare**.
- **[references/construction-and-math.md](./references/construction-and-math.md)** — Exact construction recipes: circle-first boolean construction, golden-ratio / Fibonacci circle ratios, Apple $G^2$ superellipse squircle math, keyline safe zones, `30°` isometric hex vertex lattice, and responsive optical cuts (`1024px` down to `16px`).
- **[scripts/icon_kit.py](./scripts/icon_kit.py)** — Zero-dependency Python tool to generate exact superellipse paths, construction grid overlays, automated SVG geometry audits, multi-scale visual proof sheets (16px–512px, light/dark, monochrome, squint-blur test), and PNG exports.

---

## Core Design Philosophy

1. **One Concept, Ruthless Reduction.** A great mark fuses at most **two** visual ideas (usually one: *Cursor* = cube + pointer, *Linear* = circle + velocity cuts, *Vercel* = peak + apex). If you have to explain three metaphors, delete two.
2. **Silhouette Before Surface.** Every mark must read instantly in pure `#000` on `#FFF` and pass the **Squint / Blur Test** (`3px` Gaussian blur). Color, gradients, glass, and glow elevate a strong silhouette—they never rescue a weak one.
3. **Circle-First & Grid-Locked Geometry.** Derive curves from intersecting/tangent circles, exact `A` circular arcs, integer/$\phi$ radius ratios, or a `30°` isometric lattice—never eyeball lumpy freehand cubic Béziers.
4. **Optical Truth Beats Mathematical Truth.** Geometry builds the skeleton; the human eye finishes it:
   - Circles and pointed apexes **overshoot** square keylines by `3–5%` to look equal in height.
   - Triangles, arrows, and play buttons center on their **visual centroid**, not bounding-box midpoint (typically shifted `4–8%` toward the heavy base or apex balance point).
   - Concentric nested corners obey $R_{\text{outer}} = R_{\text{inner}} + d$ (inset distance), never equal radii.
   - Eliminate **accidental tangents**: two edges either fuse cleanly on a shared vertex/tangent or separate by at least `1.5×` the minimum negative-space module.
5. **16px Is the Real Boss.** Anything narrower than `~4%` of the canvas width vanishes or turns to gray mud at `16×16`. Design the master mark on `512×512` or `1024×1024` (or `24×24` for UI glyphs), then test live at `16px` and create a simplified **Favicon Cut** if fine detail collapses.

---

## The 7-Step Icon Architect Workflow

### Step 1: Distill the Brief & Select the Archetype

Before writing a single `<path>`, explicitly state:
- **Core Metaphor (1 sentence):** What the product *is* or *does* at its deepest level.
- **Target Surface:** App Icon (macOS/iOS/Desktop dock), Brand Symbol (standalone mark), Favicon (`16–32px`), or UI System Glyph (`16–24px`).
- **Chosen Archetype** (from [references/archetypes-and-references.md](./references/archetypes-and-references.md)):
  1. **Circle-Subtracted / Boolean Primitive** (*Linear, Vercel, Beats*) — timeless, scalable, sharpest at `16px`.
  2. **Circle-Grid / Modular Tangent Construction** (*Figma, OpenAI, Airbnb, Slack*) — organic mathematical flow, zero kinks.
  3. **Isometric Planar Fold / Value Polyhedron** (*Cursor, Obsidian, Supabase, Dropbox*) — sculptural 3D depth with zero strokes.
  4. **Tactile Hardware / Illuminated Keycap** (*Raycast, Ghostty, Apple Pro Apps*) — physical craft, matte chassis, subtle emissive accent.
  5. **High-Contrast Typographic Monogram** (*T3, Notion, Framer, Resend*) — bold custom letterform or cut ligature.
  6. **Layered Glass / Luminous Atmospheric Squircle** (*macOS Liquid Glass, Arc, Warp, Zed*) — depth via concentric glazing, `12 o'clock` key light, specular top rim.
  7. **Negative-Space / Figure-Ground Emblem** (*FedEx-tier wit, Linear, Cursor*) — secondary symbol carved cleanly out of primary mass.
  8. **UI System Glyph** (*SF Symbols, Lucide, Phosphor*) — `24×24` pixel-snapped grid, `1.5–2px` stroke, `currentColor`.

### Step 2: Establish the Construction System

Choose **one** underlying geometric framework and compute exact coordinates (see [references/construction-and-math.md](./references/construction-and-math.md)):
- **App Icon Container:** Always use a true $G^2$ **continuous-curvature superellipse** (`n ≈ 5.0`), never a crude `<rect rx="...">` circular-arc box that pinches at the tangent join. Generate exact paths via:
  ```bash
  python3 ~/.agents/skills/icon-design/scripts/icon_kit.py squircle --size 1024 --inset 64 --n 5.0
  ```
- **Brand Symbol / Circle-Grid:** Define base modulus `u`, primary circle radii (`r`, `r/2`, `r/φ`), and exact intersection/tangent coordinates.
- **Isometric / Faceted Polyhedron:** Lock every vertex to the `30°` hexagonal lattice (`cos 30° = 0.8660254`) so adjacent planes share identical floating-point vertices with zero seam gaps.
- **Typographic Monogram:** Convert letterforms into explicit geometric `<path>` geometry (never ship live `<text>` tags that depend on system fonts). Tune kerning, optical baseline overshoot, and counter openness manually.

### Step 3: Draft in Pure Monochrome First

Build the core mark in flat `#111111` on `#FFFFFF` first. Verify:
- Does the outer silhouette read in `< 0.5` seconds?
- Does every negative-space gap stay crisp and open when scaled to `16px`?
- Is visual mass balanced across horizontal and vertical axes (or intentionally weighted for directional motion)?
- Are there zero accidental tangents, hairline slivers, or awkward acute spikes?

### Step 4: Engineer Clean Vector Geometry

Follow strict vector hygiene:
- **Canvas:** `viewBox="0 0 512 512"` or `"0 0 1024 1024"` for brand/app icons; `"0 0 24 24"` for UI glyphs.
- **Extrema Nodes Only:** Place curve anchor points at horizontal/vertical tangents (`0°/90°/180°/270°`) and use exact SVG `A` arcs wherever a curve belongs to a circle.
- **Precision:** Round coordinates to `2` decimal places (`0.01`). Never emit raw `12`-decimal noise.
- **No Unconverted Fonts:** Never use `<text>` in final brand/app icon SVGs—construct letterforms as pure geometric `<path>` data so rendering is 100% deterministic everywhere.
- **Crisp Joins & Micro-Fillets:** Where appropriate (like *Linear*'s inner diagonal ends), apply tiny consistent fillets (`r = 1–2%` of canvas) to keep mechanical shapes refined rather than razor-harsh. For crisp architectural origami (like *Cursor*), keep sharp exact shared vertices (`0` fillet).
- **UI Icons:** Use `currentColor`, integer pixel-grid coordinates, and consistent `stroke-linecap` / `stroke-linejoin`.

### Step 5: Apply Materiality, Lighting & Color (When Appropriate)

Match surface treatment to the archetype—never bolt gradients onto a mark that is stronger flat:
- **Single Key Light:** Keep lighting strictly consistent across every layer (default: top-down `12 o'clock` or `11 o'clock` studio softbox).
- **Specular Top Rim (App Icons):** Add a crisp `1–2px` inner highlight along the top edge (`rgba(255,255,255,0.14–0.28)` fading vertically to `0`) to give the squircle physical thickness.
- **Concentric Bevels:** Inner keycaps/plates obey $R_{\text{inner}} = R_{\text{outer}} - \text{inset}$ (use `icon_kit.py squircle --inset ...`).
- **Tactile Matte & Emissive Spill (*Raycast* style):** Keep the base chassis neutral charcoal (`#121316`–`#1D1E22`), pair with **one** controlled emissive accent glow (`feGaussianBlur` clipped tightly to the recess well), and add ultra-subtle fractal noise (`opacity: 0.025–0.04`) if simulating anodized metal or matte polymer.
- **Planar Value Stepping (*Cursor* style):** Zero strokes, zero blurs. Define 4–6 clean tonal planes with deliberate luminance contrast (`#F0F0F0`, `#C4C4C4`, `#8A8A8A`, `#585858`, `#363636`) so light direction alone sculpts 3D form.
- **Color Discipline:** Max 1–2 brand hues + neutral monochrome anchor, unless the concept explicitly represents multi-module synthesis (*Figma, Slack*).

### Step 6: Audit & Visually Proof Every Scale

Never declare an icon done without running automated auditing **and** inspecting it visually across real sizes and backgrounds:

```bash
# 1. Automated SVG structural & geometry audit
python3 ~/.agents/skills/icon-design/scripts/icon_kit.py audit path/to/icon.svg

# 2. Generate multi-scale visual proof sheet (16px–512px, light/dark, mono, blur/squint, grid overlay)
python3 ~/.agents/skills/icon-design/scripts/icon_kit.py sheet path/to/icon.svg -o /tmp/icon-proof.html

# 3. Export raster PNGs / favicon pack (if a renderer like rsvg-convert/resvg/inkscape/chrome is available)
python3 ~/.agents/skills/icon-design/scripts/icon_kit.py export path/to/icon.svg -o dist/icons/
```

When preview tools (`html_preview` + `html_render`) are available, render the proof sheet HTML to inspect the actual pixels visually! Check:
- **16px & 24px row:** Still recognizable? Gaps open? No blurred mud?
- **Monochrome Black & White:** Still strong with all color stripped?
- **Squint / Blur Test:** Primary silhouette holds together as one iconic shape?
- **Dark vs. Light Background:** Edge contrast works on both `#FFFFFF` and `#0B0D10`? (Add a subtle `1px` `rgba(255,255,255,0.08)` rim or dark-mode variant if a dark squircle disappears into dark mode.)

### Step 7: Optical Polish & Deliver Responsive Cuts

If visual inspection reveals any weakness—off-center gravity, pinched corners, cramped padding, muddy 16px gaps—fix the geometry mathematically and re-run the proof sheet.

For production systems, ship clean cuts as needed:
- `icon.svg` — Master vector (app icon or full brand mark).
- `icon-mono.svg` — Pure `currentColor` monochrome mark for headers, footers, watermarks, and dark/light inversion.
- `favicon.svg` — Simplified high-contrast cut optimized for `16×16` / `32×32` browser tabs (thicker gaps, fewer subdivisions, zero micro-text).

---

## Anti-Slop Red Flags (Before You Finish)

| Red Flag | Why It Fails | Exact Fix |
| --- | --- | --- |
| Generic AI clichés (4-point sparkles, neon brain, generic globe, lightbulb) | Zero brand equity; looks generated in 2 seconds | Derive a geometric abstraction from the product's unique mechanism |
| Circular-arc `<rect rx="220">` used as an Apple squircle | Visible $G^1$ curvature "pinch" where flat edge meets arc | Generate a true $G^2$ superellipse (`n ≈ 5.0`) via `icon_kit.py squircle` |
| Equal corner radius on nested inner and outer frames | Corners look pinched and uneven diagonally | Enforce concentricity: $R_{\text{inner}} = R_{\text{outer}} - \text{inset}$ |
| Triangle / arrow centered by bounding box | Visually feels pulled backward or off-axis | Shift toward visual centroid (`+4%` to `+8%` optical nudge) |
| Live `<text>` elements in SVG | Font substitutes silently on other OSes/browsers, breaking alignment | Construct letterforms as exact geometric `<path>` shapes |
| Negative-space gaps `< 4%` of canvas width | Plugs shut into a blurry smudge at `16px`–`24px` | Widen channels to `≥ 5–7%` or create a dedicated `favicon.svg` cut |
| Accidental near-tangents (`1–3px` hairlines between shapes) | Creates visual vibration and rasterization artifacts | Either fuse onto a shared vertex/tangent or open gap `≥ 1.5×` module |
| Strokes used to separate isometric planes | Looks amateur and muddies at small sizes | Use zero strokes + adjacent shared vertices + clean planar value contrast |
| Multiple conflicting light sources or rainbow gradients | Feels noisy, dated, and visually incoherent | Lock one `12 o'clock` key light and max 1–2 deliberate hues |
| No multi-scale inspection | Looks passable at `512px`, completely illegible at `16px` | Run `icon_kit.py audit` and inspect `icon_kit.py sheet` before shipping |
