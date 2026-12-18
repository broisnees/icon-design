# Master Icon Design Vocabulary

Precise craft terminology for thinking, designing, critiquing, and engineering icons at principal-designer level.

---

## 1. Geometry & Curve Mechanics

- **Superellipse / Squircle ($G^2$ Continuous Curvature):** A curve defined by $|x/a|^n + |y/b|^n = 1$ (typically $n \approx 4.5\text{--}5.2$ for modern Apple/macOS/iOS app icons, roughly equivalent to `~22.37%` corner radius with `60%` Figma corner smoothing). Unlike a standard circular-arc rounded rectangle ($G^1$ tangent continuity, where curvature jumps abruptly from `0` to `1/R` and causes a visible visual "pinch"), a superellipse transitions curvature smoothly ($G^2$), matching physical industrial design.
- **Circle-First Construction (Boolean Circle Grid):** Building complex organic or abstract marks strictly from intersecting and tangent circles (often scaled by integer multiples `1:2:3:4` or the Golden Ratio $\phi \approx 1.618$ / Fibonacci sequence `1, 2, 3, 5, 8, 13`), then extracting silhouettes via boolean operations (**Unite, Subtract, Intersect, Exclude**). Eliminates awkward hand-drawn lumps and guarantees harmonic curvature.
- **Extrema Nodes:** Placing Bézier anchor points strictly at the horizontal (`0°`, `180°`) and vertical (`90°`, `270°`) extremes of every curve. Keeps curves predictable, smooth, minimal in node count, and artifact-free when scaling or hinting.
- **Handle Discipline & $\kappa$ Constant:** For a clean `90°` circular quarter-arc of radius $r$, cubic Bézier handle length is $\kappa \cdot r \approx 0.55228475 \cdot r$. Never cross handles, never use asymmetric handle lengths on symmetric arcs, and prefer exact SVG `A rx ry ...` elliptical/circular arc commands whenever a curve is truly circular.
- **Tangent Continuity & Accidental Tangents:**
  - *Intentional Tangent:* A line or circle touching another curve at exactly one point with matching slope—creates structural lock and seamless flow.
  - *Accidental Tangent (Forbidden):* Two shapes coming awkwardly close (`1–3%` apart) or barely kissing at an unintended corner. Creates visual tension and collapses into ugly blobs at `16px`. Fix by either fusing cleanly or separating by at least `1.5×` the base gap module.
- **Concentricity:** Nested rounded shapes must share the same arc center, obeying $R_{\text{outer}} = R_{\text{inner}} + d$, where $d$ is the inset/padding distance. Equal radii on outer and inner borders make corners look pinched and diagonally thicker.
- **Modulus / Base Unit ($u$):** The fundamental unit of the construction grid from which every stroke width, gap width, corner radius, and margin derives (e.g., `u = 16px` on a `512px` canvas; stroke = `2u`, gap = `1.5u`, fillet = `0.5u`).
- **Fillet vs. Chamfer:**
  - *Fillet:* Rounded internal or external corner softening harsh geometric intersections (e.g., *Linear*'s micro-radiused diagonal cut tips).
  - *Chamfer:* Angled `45°` or `30°` flat bevel cut replacing a sharp vertex, conveying industrial, machined, or precision-engineering character.
- **Isometric Lattice (`30° / 60° / 90°`):** A triangular grid oriented at `±30°` from horizontal (`cos 30° = 0.8660254`, `sin 30° = 0.5`). All vertical lines remain vertical; depth axes run along `±30°`. Produces crisp 3D polyhedra with zero perspective distortion (*Cursor, Dropbox, Notion, Kubernetes*).

---

## 2. Optical Craft & Perceptual Corrections

Pure math often looks subtly *wrong* to the human visual cortex. Great icon designers compensate optically:

- **Optical Overshoot:** A circle or pointed triangle of identical mathematical height `H` to a square looks smaller because it touches the top/bottom bounds at only a single point. Extend circular edges and sharp apexes **3–5% past** the square keyline so all shapes appear visually equal in mass.
- **Optical Centering (Visual Centroid vs. Bounding Box):** Asymmetric shapes (triangles, arrows, play buttons, letter `P`, crescents) look off-center when placed at geometric bounding-box center. Center them on their **visual center of mass (centroid)**—e.g., shift a right-pointing equilateral triangle `+6%` to `+8%` right inside a circular or square container.
- **Visual Weight / Dark Mass:** The perceived "heaviness" of a filled shape. Two icons of the same width can feel radically different in scale if one is a solid square and the other is a thin wireframe diamond. Balance icons by **surface area / optical mass** (~`55–68%` visual fill inside an app squircle), not raw bounding-box width.
- **Optical Stroke Compensation:** Horizontal strokes appear slightly thicker than identical vertical strokes; curved strokes appear thinner at their apexes; dense intersections swell visually. On tight geometric marks and monograms, thin horizontal bars by `3–6%` and open tight vertices slightly so weight reads uniformly.
- **Ink Traps:** Small intentional notched cutouts or subtle thinnings inside acute internal junctions (like the crotch of an `M`, `N`, `W`, or sharp chevron) that prevent dark mass from clumping into a visually heavy blob at small sizes (`16–24px`).
- **Counter & Aperture:** Borrowed from type design:
  - *Counter:* Fully enclosed negative space inside a glyph (the hole of `O`, `P`, `0`, or OpenAI's central hexagon).
  - *Aperture:* Partially open negative-space gateway (the openings of `C`, `3`, `e`, or a wrench head). Tight apertures slam shut at `16px`—keep them generous and deliberate.
- **Figure-Ground & Gestalt Closure:** Designing negative space so the brain actively completes a secondary silhouette without needing explicit outlines (e.g., *Cursor*'s arrow emerging from cube facets, *Linear*'s diagonal velocity beams slicing a sphere).
- **Squint Test (Blur Test):** Blurring an icon (`3–4px` Gaussian blur at `128px`) or viewing it at arm's length. If the icon dissolves into unrecognizable gray soup, the silhouette and value contrast are too weak.

---

## 3. Lighting, Materiality & Surface Craft (App Icons)

When designing rich desktop/mobile app icons (*Raycast, macOS, Arc, Warp, Zed*):

- **Key Light Discipline:** Establish one consistent virtual light source—standard is **`12 o'clock` overhead** (Apple macOS/iOS convention) or **`11 o'clock` subtle top-left**. Every top bevel, specular rim, gradient falloff, and cast drop shadow must agree with that single light vector.
- **Planar Value Stepping:** Sculpting 3D volume purely through flat tonal planes (4–6 deliberate luminance steps from highlight to deep shadow) with **zero outlines or strokes** (*Cursor, Obsidian*). Adjacent planes must share exact mathematical vertices.
- **Specular Top Rim (Bevel Highlight):** A razor-thin `1–2px` inner highlight along the top edge of a squircle or raised plate (`#FFFFFF` at `14–28%` opacity fading to `0%` down the sides). Immediately makes a flat vector read as machined glass, anodized aluminum, or tactile polymer.
- **Ambient Occlusion (Contact Shadow) vs. Cast Shadow:**
  - *Contact Shadow (AO):* Tight, dark, short-radius shadow directly beneath a raised element (`dy: 2–4px, blur: 4–8px, opacity: 0.45–0.65`) that anchors it physically to the surface.
  - *Cast / Ambient Shadow:* Softer, wider, lower-opacity shadow (`dy: 12–24px, blur: 24–40px, opacity: 0.18–0.30`) conveying elevation height. Never rely on one muddy medium blur.
- **Emissive Rim-Spill / Under-Glow (*Raycast* Craft):** Confined colored luminescence glowing from beneath a raised cap or emblem and gently tinting the adjacent recessed bevel wall. Must be tightly clipped and contrasted against a dark, neutral matte chassis—never flood the entire canvas in neon fog.
- **Micro-Grain / Tactile Noise:** Ultra-subtle monochrome noise (`2–4%` opacity) over smooth dark gradients prevents 8-bit color banding and evokes bead-blasted aluminum or matte PBT keycap texture.
- **Dark-Mode Edge Survival:** A dark squircle (`#0D0E12`) vanishes on dark-mode docks (`#111215`) unless protected by a subtle outer/inner hairline rim (`rgba(255,255,255,0.08–0.14)`).

---

## 4. Mark Taxonomy & Responsive Cuts

- **Pictorial Mark:** Recognizable simplified real-world silhouette (*Apple, GitHub, Ghostty*).
- **Abstract Geometric Mark:** Pure mathematical form evoking speed, convergence, structure, or flow (*Linear, Vercel, OpenAI, Stripe*).
- **Monogram / Lettermark:** Custom-constructed 1–3 character typographic emblem (*T3, Notion, Framer, Figma*).
- **Combination / Badge Icon:** Container chassis (superellipse/hardware frame) housing a core mark (*Raycast, T3, macOS app icons*).
- **UI System Glyph:** Functional interface icon (`16px` / `20px` / `24px` pixel grid, `currentColor`, `1.5–2px` optical stroke, paired outline/solid states).
- **Responsive Optical Cuts:** Adapting one identity across scale tiers rather than blindly shrinking a single asset:
  - *Hero / Store Cut (`512–1024px`):* Full tactile lighting, micro-bevels, subtle grain, nuanced gradients.
  - *Standard Dock / App Cut (`64–256px`):* Clean bevels, high contrast, simplified secondary reflections.
  - *Small UI Cut (`32–48px`):* Strip micro-textures and hairlines; emphasize primary silhouette and 2–3 core values.
  - *Favicon Cut (`16×16` / `24×24`):* Boldest silhouette only, widened negative-space channels (`≥ 6–8%`), zero tiny text or thin borders.
