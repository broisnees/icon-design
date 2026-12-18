# Icon Archetypes & Reference Canon

Study how the greatest tech and identity marks achieve permanence. Every world-class icon falls cleanly into one (or a disciplined hybrid of at most two) of these **8 Master Archetypes**.

---

## Archetype 1: Circle-Subtracted / Boolean Primitive
**Reference Icons:** **Linear**, **Vercel**, **Beats**, **Medium**, **Target**

### Case Study: Linear (Circle + Progressive Diagonal Cuts)
- **Primitives:** Exactly **1 circle** minus **3 parallel diagonal bars** at `45°` across the lower-left quadrant.
- **Hidden Optical Genius:**
  - The 3 negative-space channels and the remaining solid diagonal stripes **taper progressively** from the diameter toward the bottom-left rim—creating optical velocity, motion lines, and a stylized horizon/eclipse in a single primitive.
  - Every inner corner where a diagonal cut meets the circular perimeter receives a **micro-fillet** (`~1–1.5%` of diameter) so the silhouette feels machined and software-native rather than jagged.
  - Zero strokes, zero gradients required—wins immediately in `#1C1E21` on `#FFFFFF` and at `12px` favicon scale.
- **Case Study: Vercel (Pure Apex Primitive):**
  - 1 solid equilateral/optically-tuned triangle (`height ≈ 0.866 × width`), optically centered vertically (pushed slightly up so base weight doesn't feel sunken). Ultimate reduction: 3 vertices, infinite recognition.
- **Case Study: Beats (Circle + Tangent Stem + Concentric Counter):**
  - Pure outer circle + concentric inner circle + one vertical tangent bar fused into the left edge = simultaneously a headphone profile and a lowercase `b`.
- **When to Use:** Developer tools, infrastructure, speed/workflow products, universal brand symbols that must live as favicons, CLI badges, merch, and app icons alike.
- **Construction Recipe:** Start from a master circle (`r = 0.42 × W`) or triangle, subtract `1–4` mathematically spaced geometric cuts using SVG `<mask>` or exact computed intersection paths, maintain minimum cut width `≥ 5.5%` of canvas.

---

## Archetype 2: Isometric Planar Fold / Value-Sculpted Polyhedron
**Reference Icons:** **Cursor**, **Obsidian**, **Supabase**, **Dropbox**, **Stripe**

### Case Study: Cursor (Hexagonal Isometric Cube + Planar Cursor Emergence)
- **Outer Silhouette:** Exact regular hexagon inscribed in a circle (`30°` isometric lattice: top/bottom vertices on vertical centerline, four side vertices at `±30°`).
- **Zero-Stroke Value Architecture:** No outlines, no blurs, no drop shadows. Depth and form emerge purely from **5 crisp planar luminance values** (`#EFEFEF` hero highlight → `#C2C2C2` lit lower planes → `#6E6E6E` mid-shadow left/top-left → `#565656` upper-right fold → `#3E3E3E` deep crevice).
- **Gestalt Figure-Ground Mastery:** The brightest polygon spans from the top-left vertex across to the top-right vertex and sweeps down to the bottom vertex, carving an unmistakable **3D cursor arrow** nested directly inside the cube's isometric geometry.
- **Vertex Hygiene:** Every single internal line connects two exact hexagonal/center vertices—zero floating segments, zero sub-pixel seam gaps.
- **Case Study: Supabase (Overlapping Folded Bolt):**
  - Two cleanly chamfered geometric lightning-bolt facets sharing a diagonal spine; the lower-to-upper overlap uses a crisp dark-to-emerald linear gradient to simulate a cast fold shadow without needing blur filters.
- **Case Study: Obsidian (Faceted Crystalline Shard):**
  - Asymmetric convex crystal outline subdivided into `7–9` contiguous triangular facets sharing exact interior vertices, lit from top-left using stepped violet luminance planes.
- **Case Study: Dropbox (Open-Box Isometric Rhombuses):**
  - 5 identical `30°` isometric rhombuses arranged symmetrically around an implied white negative-space diamond center.
- **When to Use:** AI editors, IDEs, databases, knowledge graphs, 3D/spatial tools, developer platforms signaling precision engineering and architectural depth.
- **Construction Recipe:** Pin all coordinates to a `30°` hex lattice (`dx = R * 0.8660254`, `dy = R * 0.5`). Use `shape-rendering="geometricPrecision"` and extend adjacent polygon edges by `0.3px` overlap (or place a matching dark backplate polygon underneath) if needed to prevent anti-aliasing hairline seams between touching polygons.

---

## Archetype 3: Tactile Hardware / Illuminated Keycap
**Reference Icons:** **Raycast**, **Ghostty**, **Apple Pro Apps (Logic / Final Cut / Terminal)**, **Teenage Engineering / Braun (Dieter Rams)**

### Case Study: Raycast (Recessed Matte Keycap + Emissive Rim-Spill)
- **Layered Hardware Anatomy (Back → Front):**
  1. **Outer Bezel Chassis:** Continuous-curvature squircle (`G²` superellipse) in machined dark anodized gunmetal (`#2B2D31` → `#17181B`) with subtle directional top-edge metallic sheen and ultra-fine bead-blasted micro-grain (`2.5%` noise).
  2. **Recessed Well & Emissive Rim-Spill:** Inset concentric squircle well (`R_well = R_outer - bezel_width`) holding a tight coral-red emissive under-glow (`#FF5454` / `#FF2E4C`) that blooms gently beneath the keycap's lower/side skirt and casts warm bounce light onto the inner chamfer.
  3. **Raised Matte Keycap:** Concentric inner squircle (`#18191C` → `#121315`) with a razor-sharp `1px` specular top highlight (`white/16%`) and tight dark contact shadow anchoring it inside the well.
  4. **Precision Emblem (Upper-Right) + Crisp Geometric Detail:** The rotated-square ray emblem (parallel diagonal stripes interrupted around a central solid square) sits with balanced negative-space margins and soft controlled bloom—restrained to **one** emissive accent color.
- **Case Study: Ghostty (Hardware Terminal Bezel + Minimalist Character):**
  - Dark recessed CRT/terminal squircle with subtle blue/indigo glass depth framing a hyper-minimal rounded ghost silhouette (two tiny pill eyes, zero visual clutter).
- **When to Use:** Desktop macOS/Windows/Linux launcher apps, terminals, productivity suites, creative studio software, hardware-inspired utilities where the icon lives large in a dock or app switcher.
- **Construction Recipe:** Build strictly concentric superellipses (`icon_kit.py squircle --inset ...`), enforce `12 o'clock` key light, keep chassis neutral dark (`#111215`–`#26282E`), limit emissive accent to **one** hue, and always create a flat monochrome companion `favicon.svg` (never shrink a detailed keycap with small text into a `16px` tab!).

---

## Archetype 4: High-Contrast Typographic Monogram
**Reference Icons:** **T3**, **Notion**, **Framer**, **Resend**, **Cal.com**, **Clerk**, **IBM (Paul Rand)**

### Case Study: T3 (Pure Black Superellipse + Custom Geometric White Letterforms)
- **Container:** Pure `#000000` continuous-curvature squircle (`G²`, ~`22.37%` effective corner radius). Maximum `21:1` luminance contrast.
- **Letterform Architecture:**
  - Bold geometric grotesk `T` and `3` spanning ~`70–74%` of container width and ~`44–48%` height, leaving generous calm negative margins on all four sides.
  - **Optical Alignment:** Top horizontal stroke of `T` aligns flush with the flat top terminal of `3`. The bottom curve of `3` extends slightly lower (**optical overshoot**) than `T`'s flat foot so both glyphs feel planted on the same visual baseline.
  - **Negative-Space Channel:** The tight vertical gutter between `T`'s right bar tip and `3`'s top bar stays crisp and unmistakably separate even at `16px`.
  - **Custom-Cut Terminals:** Clean horizontal/diagonal cuts on the `3`'s lower terminal and crisp interior counter give it signature custom-drawn authority—not a lazy default font drop-in.
- **Case Study: Notion (Extruded 3D Serif Monogram):**
  - Classical high-contrast serif `N` mounted on the front face of a subtle isometric white cube, unified by a bold black outer silhouette stroke (`~7%` of canvas width).
- **Case Study: Framer (Modular Architectural `F`):**
  - Built purely from a `2×3` square grid of sheared `45°` right-triangles and rectangles—zero curves, razor-sharp modernist geometry.
- **When to Use:** High-recognition brand identities, developer tools, AI chat/code workspaces, SaaS products with short `1–3` character initials where instant legibility at `16px` is paramount.
- **Construction Recipe:** Always convert letterforms into pure explicit geometric `<path>` shapes (never `<text>`), optically overshoot round bowls by `2–4%`, tune kerning by negative-space area (not equal horizontal distance), and ensure internal counters stay open at `16px`.

---

## Archetype 5: Circle-Grid & Modular Tangent Construction ("Everything From Circles")
**Reference Icons:** **Figma**, **OpenAI**, **Airbnb**, **Slack**, **Twitter (classic)**, **Apple (classic)**, **Loom**

### Case Study: Figma (5 Equal-Radius Modular Primitives)
- **Grid:** Strict `2 columns × 3 rows` square grid of cell size `D` (`radius r = D/2`).
- **Primitives:** Every piece has the exact same radius `r`:
  - Top-left: half-capsule rounded left (`r, 0, 0, r`)
  - Top-right: half-capsule rounded right (`0, r, r, 0`)
  - Mid-left: half-capsule rounded left
  - Mid-right: pure circle (`r`)
  - Bottom-left: teardrop (`r, 0, r, r`)
- **Why It's Legendary:** Zero arbitrary numbers. Every curve shares one single radius `r`.

### Case Study: OpenAI (6-Fold Rotational Torus Weave)
- **Symmetry:** `6` identical capsule/ribbon loops rotated in `60°` increments around the canvas origin, interwoven with constant ribbon thickness `t` and constant negative-space channel, yielding an exact hexagonal central counter.

### Case Study: Airbnb Bélo (Single Continuous Tangent Loop)
- **Construction:** One unbroken uniform-stroke closed path formed by tangent circular arcs (top loop + bottom dual lobes) joined by straight tangent tangencies—encoding *people, places, love, A* in one indivisible stroke.

### Case Study: Slack (4-Fold Rotational Pill + Pin Grid)
- **Construction:** `4` identical color quadrants rotated `90°` around a strict orthogonal center cross; each quadrant pairs one rounded pill capsule (`length = 2.5u`) with one teardrop pin (`diameter = 1u`) sharing the exact same radius `r = 0.5u`.

- **When to Use:** Platforms, collaborative tools, AI/network products, social/consumer brands needing warmth, flow, organic memorability, and mathematical harmony simultaneously.
- **Construction Recipe:** Define a single base radius `r` (or Fibonacci / $\phi$ progression `r, 1.618r, 2.618r`), snap circle centers to an orthogonal or `60°` hex grid, connect arcs strictly at exact tangent points using SVG `A r r ...` commands.

---

## Archetype 6: Layered Glass / Luminous Atmospheric Squircle
**Reference Icons:** **Apple macOS / iOS Liquid Glass**, **Arc**, **Warp**, **Zed**, **Craft**, **Linear (Desktop App Icon)**

- **Anatomy:**
  - Continuous-curvature superellipse (`G²`, `n ≈ 5.0`).
  - Subtle vertical ambient gradient background (deep obsidian `#181A20` → `#0B0C10`, or rich luminous brand hue with subtle radial top bloom).
  - Crisp `1px` specular top inner-stroke (`white/18–28%` fading vertically to `white/4%` at bottom).
  - Elevated center symbol (sized `~52–60%` of container width) with subtle top bevel highlight and dual-layer contact + ambient shadow beneath it.
  - Optional translucent frosted-glass overlapping layer (`backdrop`/gradient white-to-transparent sheen at `12–22%` opacity) creating spatial depth without muddying the core glyph.
- **When to Use:** Modern macOS/iOS desktop and mobile app icons that must look native alongside Apple's first-party dock icons.

---

## Archetype 7: Negative-Space / Figure-Ground Wit
**Reference Icons:** **FedEx (hidden arrow)**, **Linear**, **Cursor**, **Beats**, **NBC**, **Spartan Golf**, **Paul Rand's Westinghouse / NeXT**

- **Principle:** Two symbols occupy the exact same pixels—one in positive mass, one in carved negative space—creating a memorable "aha!" moment that locks into human memory permanently.
- **Rule:** Never force cleverness at the expense of clarity. The primary silhouette must still read effortlessly in `0.3s` even if the viewer hasn't noticed the hidden figure yet.

---

## Archetype 8: UI System Glyph (16px / 20px / 24px Pixel-Snapped)
**Reference Systems:** **SF Symbols**, **Lucide**, **Phosphor**, **Radix Icons**, **Heroicons**, **Susan Kare's original Mac icons**

- **Rules:**
  - Design strictly on `24×24` (or `16×16` / `20×20`) viewBox with `2px` live padding (`20×20` active live area inside `24×24`).
  - Snap horizontal/vertical strokes to half-pixel centers (`x.5` for `1px` strokes, integer coordinates for `2px` strokes) so edges render razor-sharp without blurry anti-aliasing.
  - Match stroke weight across the entire family (`1.5px` regular, `2px` medium), unify `stroke-linecap="round"` and `stroke-linejoin="round"` (or crisp `"square"`/`"miter"` across the whole set—never mix randomly).
  - Always use `currentColor`—never hardcode hex colors inside UI glyphs.
  - Provide paired **outline** (default) and **filled** (active/selected) cuts.

---

## Quick Decision Matrix: Choosing the Right Archetype

| Product / Goal | Best Archetype | Anchor Reference |
| --- | --- | --- |
| Dev tool, API, infra, CLI, speed-focused SaaS | Circle-Subtracted Primitive or Isometric Fold | Linear, Vercel, Cursor, Supabase |
| Desktop / macOS / iOS flagship app icon | Tactile Hardware or Layered Glass Squircle | Raycast, Ghostty, Apple macOS |
| Short brand name (`1–3` chars) / crisp favicon | High-Contrast Typographic Monogram | T3, Framer, Notion, Resend |
| Creative, AI, network, collaborative platform | Circle-Grid / Rotational Symmetry | Figma, OpenAI, Slack, Airbnb |
| In-app buttons, toolbars, navigation | UI System Glyph (`24×24`, `currentColor`) | SF Symbols, Lucide, Phosphor |
