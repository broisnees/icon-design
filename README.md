# icon-design

A Claude skill for app icons, brand marks, monograms, favicons and custom SVG glyphs.

It builds every mark from geometry instead of freehand paths:

- **Circle-first construction.** Curves come from intersecting and tangent circles, exact arcs, and integer or golden-ratio radii.
- **Real squircles.** App icon containers are continuous-curvature superellipses (n ≈ 5), not `rect rx` boxes that pinch at the corners.
- **Isometric planes.** Faceted marks sit on a 30° lattice with shared vertices and no seam gaps.
- **Optical compensation.** Overshoot, visual-centroid centering and concentric radii, so shapes look right and not just measure right.
- **Tactile lighting.** One key light, specular top rim, planar value stepping.
- **Proofed at every size.** Nothing ships until it reads at 16px, in mono, on light and dark, and through a squint blur.

## What's inside

| Path | What it is |
|---|---|
| [SKILL.md](SKILL.md) | The 7-step workflow and the anti-slop red flags |
| [references/vocabulary.md](references/vocabulary.md) | Icon-design vocabulary: extrema, G² curvature, overshoot, ink traps, visual mass |
| [references/archetypes-and-references.md](references/archetypes-and-references.md) | 8 icon archetypes with anatomy breakdowns of well-known marks |
| [references/construction-and-math.md](references/construction-and-math.md) | Construction recipes: circle grids, superellipse math, keylines, isometric lattice, favicon cuts |
| [scripts/icon_kit.py](scripts/icon_kit.py) | Zero-dependency tool for squircle paths, SVG audits, multi-scale proof sheets and PNG export |

## Install

```bash
git clone https://github.com/broisnees/icon-design.git ~/src/icon-design
bash ~/src/icon-design/install.sh            # into ~/.claude/skills
bash ~/src/icon-design/install.sh --project  # into ./.claude/skills
```

Then ask Claude to design an icon, or run `/icon-design`.

## icon_kit.py

```bash
python3 scripts/icon_kit.py squircle --size 1024 --inset 64 --n 5.0   # exact superellipse path
python3 scripts/icon_kit.py audit icon.svg                            # geometry audit
python3 scripts/icon_kit.py sheet icon.svg -o proof.html              # 16px to 512px proof sheet
python3 scripts/icon_kit.py export icon.svg -o dist/icons/            # PNGs and favicon pack
```

## License

MIT
