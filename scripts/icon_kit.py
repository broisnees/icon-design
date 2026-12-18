#!/usr/bin/env python3
"""
icon_kit.py — Zero-dependency toolkit for master-level icon design.

Subcommands:
  squircle  Generate exact G2 continuous-curvature superellipse SVG path(s)
  grid      Generate architectural construction-grid SVG overlay (keyline, golden, isometric)
  audit     Run structural, optical-scale, and vector-hygiene audit on an SVG icon
  sheet     Generate a self-contained multi-scale HTML visual proof sheet
  export    Export multi-resolution PNGs via available local renderers
"""

from __future__ import annotations

import argparse
import base64
import html
import math
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Superellipse (G2 Continuous-Curvature Squircle) Generator
# ---------------------------------------------------------------------------

def superellipse_points(
    cx: float, cy: float, rx: float, ry: float, n: float = 5.0, samples: int = 32
) -> list[tuple[float, float]]:
    """Sample exact points on |(x-cx)/rx|^n + |(y-cy)/ry|^n = 1 at uniform arc-length intervals."""
    if samples < 8 or samples % 4 != 0:
        samples = max(8, ((samples + 3) // 4) * 4)

    exp = 2.0 / n
    # Oversample first quadrant [0, pi/2] densely, then resample by exact arc length
    # so quadrant extrema (0°, 90°, 180°, 270°) are exact and chord spacing is uniform.
    dense_steps = 1024
    q_pts: list[tuple[float, float]] = []
    cum_len: list[float] = [0.0]
    for i in range(dense_steps + 1):
        t = (0.5 * math.pi * i) / dense_steps
        ct = math.cos(t)
        st = math.sin(t)
        x = rx * (ct ** exp) if ct > 0 else 0.0
        y = ry * (st ** exp) if st > 0 else 0.0
        if i > 0:
            dx = x - q_pts[-1][0]
            dy = y - q_pts[-1][1]
            cum_len.append(cum_len[-1] + math.hypot(dx, dy))
        q_pts.append((x, y))

    q_samples = samples // 4
    total_q = cum_len[-1]
    quad: list[tuple[float, float]] = [(rx, 0.0)]
    j = 0
    for k in range(1, q_samples):
        target = (total_q * k) / q_samples
        while j + 1 < len(cum_len) and cum_len[j + 1] < target:
            j += 1
        seg = cum_len[j + 1] - cum_len[j]
        frac = (target - cum_len[j]) / seg if seg > 0 else 0.0
        ux = q_pts[j][0] + frac * (q_pts[j + 1][0] - q_pts[j][0])
        uy = q_pts[j][1] + frac * (q_pts[j + 1][1] - q_pts[j][1])
        quad.append((ux, uy))

    # Mirror quadrant across all 4 quadrants clockwise (SVG Y-down: right -> bottom -> left -> top)
    pts: list[tuple[float, float]] = []
    # Q1: (cx + x, cy + y) from (rx, 0) to (0, ry)
    for ux, uy in quad:
        pts.append((cx + ux, cy + uy))
    # Q2: (cx - y_rev, ...) -> from (0, ry) to (-rx, 0)
    pts.append((cx, cy + ry))
    for ux, uy in reversed(quad[1:]):
        pts.append((cx - ux, cy + uy))
    # Q3: from (-rx, 0) to (0, -ry)
    pts.append((cx - rx, cy))
    for ux, uy in quad[1:]:
        pts.append((cx - ux, cy - uy))
    # Q4: from (0, -ry) back toward (rx, 0)
    pts.append((cx, cy - ry))
    for ux, uy in reversed(quad[1:]):
        pts.append((cx + ux, cy - uy))

    return pts


def catmull_rom_closed_svg_path(pts: list[tuple[float, float]], precision: int = 2) -> str:
    """Convert closed sampled points into a smooth cubic Bezier SVG path."""
    m = len(pts)
    if m < 4:
        raise ValueError("Need at least 4 points for closed curve.")

    fmt = f"{{:.{precision}f}}"

    def p(idx: int) -> tuple[float, float]:
        return pts[idx % m]

    parts = [f"M {fmt.format(pts[0][0])} {fmt.format(pts[0][1])}"]
    for i in range(m):
        p0 = p(i - 1)
        p1 = p(i)
        p2 = p(i + 1)
        p3 = p(i + 2)
        c1x = p1[0] + (p2[0] - p0[0]) / 6.0
        c1y = p1[1] + (p2[1] - p0[1]) / 6.0
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0
        c2y = p2[1] - (p3[1] - p1[1]) / 6.0
        parts.append(
            f"C {fmt.format(c1x)} {fmt.format(c1y)} "
            f"{fmt.format(c2x)} {fmt.format(c2y)} "
            f"{fmt.format(p2[0])} {fmt.format(p2[1])}"
        )
    parts.append("Z")
    return " ".join(parts)


def build_squircle_path(
    size: float = 1024.0,
    inset: float = 64.0,
    n: float = 5.0,
    samples: int = 32,
) -> str:
    """Generate a smooth G2 superellipse path centered in a square canvas."""
    c = size / 2.0
    r = c - inset
    if r <= 0:
        raise ValueError(f"inset ({inset}) must be smaller than size/2 ({c}).")
    # Use 32 samples (8 per quadrant) with Catmull-Rom -> cubic Bezier:
    # sub-0.05px accuracy on 1024px canvas while remaining clean and compact.
    pts = superellipse_points(c, c, r, r, n=n, samples=samples)
    return catmull_rom_closed_svg_path(pts, precision=2)


def cmd_squircle(args: argparse.Namespace) -> int:
    d = build_squircle_path(size=args.size, inset=args.inset, n=args.n, samples=args.samples)
    if args.svg:
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {args.size:g} {args.size:g}">\n'
            f'  <path d="{d}" fill="#111111" />\n'
            f"</svg>\n"
        )
        print(svg, end="")
    else:
        print(d)
    return 0


# ---------------------------------------------------------------------------
# 2. Architectural Construction Grid Generator
# ---------------------------------------------------------------------------

def build_grid_overlay_group(size: float = 512.0, kind: str = "keyline") -> str:
    c = size / 2.0
    lines: list[str] = [
        f'<g id="icon-construction-grid" fill="none" stroke="#38BDF8" '
        f'stroke-opacity="0.55" stroke-width="{max(size * 0.002, 0.75):.2f}">'
    ]
    # Center crosshairs & 45° diagonals
    lines.append(f'  <line x1="0" y1="{c:.2f}" x2="{size:.2f}" y2="{c:.2f}" stroke-dasharray="6 4"/>')
    lines.append(f'  <line x1="{c:.2f}" y1="0" x2="{c:.2f}" y2="{size:.2f}" stroke-dasharray="6 4"/>')
    lines.append(f'  <line x1="0" y1="0" x2="{size:.2f}" y2="{size:.2f}" stroke-opacity="0.35"/>')
    lines.append(f'  <line x1="{size:.2f}" y1="0" x2="0" y2="{size:.2f}" stroke-opacity="0.35"/>')

    if kind in ("keyline", "all"):
        # App squircle keyline (87.5%)
        sq_inset = size * 0.0625
        sq_d = build_squircle_path(size=size, inset=sq_inset, n=5.0, samples=32)
        lines.append(f'  <path d="{sq_d}" stroke="#F472B6" stroke-opacity="0.7"/>')
        # Square keyline (75%)
        s = size * 0.75
        o = (size - s) / 2.0
        lines.append(f'  <rect x="{o:.2f}" y="{o:.2f}" width="{s:.2f}" height="{s:.2f}"/>')
        # Circle keyline (+optical overshoot: 81.25% diameter)
        r_outer = size * 0.40625
        lines.append(f'  <circle cx="{c:.2f}" cy="{c:.2f}" r="{r_outer:.2f}" stroke="#34D399"/>')
        # Inner symbol safe circle (58% diameter)
        r_inner = size * 0.29
        lines.append(f'  <circle cx="{c:.2f}" cy="{c:.2f}" r="{r_inner:.2f}" stroke-dasharray="4 4"/>')

    if kind in ("golden", "all"):
        phi = 1.61803398875
        r = size * 0.40625
        for idx in range(5):
            lines.append(
                f'  <circle cx="{c:.2f}" cy="{c:.2f}" r="{r:.2f}" stroke="#FBBF24" stroke-opacity="0.6"/>'
            )
            r /= phi

    if kind in ("isometric", "all"):
        rad = size * 0.42
        hx = rad * math.cos(math.radians(30))
        hy = rad * 0.5
        verts = [
            (c, c - rad),
            (c + hx, c - hy),
            (c + hx, c + hy),
            (c, c + rad),
            (c - hx, c + hy),
            (c - hx, c - hy),
        ]
        pts_str = " ".join(f"{x:.2f},{y:.2f}" for x, y in verts)
        lines.append(f'  <polygon points="{pts_str}" stroke="#A78BFA" stroke-opacity="0.8"/>')
        for vx, vy in verts:
            lines.append(
                f'  <line x1="{c:.2f}" y1="{c:.2f}" x2="{vx:.2f}" y2="{vy:.2f}" '
                f'stroke="#A78BFA" stroke-opacity="0.5"/>'
            )

    lines.append("</g>")
    return "\n".join(lines)


def cmd_grid(args: argparse.Namespace) -> int:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {args.size:g} {args.size:g}">\n'
        f"  {build_grid_overlay_group(size=args.size, kind=args.kind)}\n"
        f"</svg>\n"
    )
    if args.output:
        Path(args.output).write_text(svg, encoding="utf-8")
        print(f"Wrote construction grid to {args.output}")
    else:
        print(svg, end="")
    return 0


# ---------------------------------------------------------------------------
# 3. Automated SVG Hygiene & Icon Design Audit
# ---------------------------------------------------------------------------

def parse_viewbox(vb: str | None) -> tuple[float, float, float, float] | None:
    if not vb:
        return None
    parts = re.split(r"[\s,]+", vb.strip())
    if len(parts) != 4:
        return None
    try:
        vals = tuple(float(x) for x in parts)
        return vals  # type: ignore[return-value]
    except ValueError:
        return None


def local_tag(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def audit_svg(svg_path: Path) -> tuple[list[str], list[str], list[str]]:
    passes: list[str] = []
    warns: list[str] = []
    fails: list[str] = []

    raw = svg_path.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        fails.append(f"Invalid XML/SVG syntax: {exc}")
        return passes, warns, fails

    if local_tag(root.tag) != "svg":
        fails.append(f"Root element is <{local_tag(root.tag)}>, expected <svg>.")
        return passes, warns, fails

    vb = parse_viewbox(root.attrib.get("viewBox"))
    if not vb:
        fails.append("Missing or malformed viewBox attribute (required for crisp scaling).")
        canvas_w = canvas_h = 512.0
    else:
        _, _, canvas_w, canvas_h = vb
        if canvas_w <= 0 or canvas_h <= 0:
            fails.append(f"Non-positive viewBox dimensions: {vb}")
        elif abs(canvas_w - canvas_h) > 0.01:
            warns.append(f"Non-square viewBox ({canvas_w:g}x{canvas_h:g}); icons work best on 1:1 viewBox.")
        else:
            passes.append(f"Clean 1:1 square viewBox ({canvas_w:g}x{canvas_h:g}).")

    is_ui_glyph = vb is not None and max(canvas_w, canvas_h) <= 32

    text_nodes = 0
    image_nodes = 0
    shape_nodes = 0
    total_path_cmds = 0
    high_precision_nums = 0
    thin_strokes: list[float] = []
    hardcoded_colors: set[str] = set()
    uses_current_color = False
    ids: list[str] = []
    rect_with_rx_large = 0

    num_re = re.compile(r"\d+\.\d{5,}")
    cmd_re = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]")

    for el in root.iter():
        tag = local_tag(el.tag)
        el_id = el.attrib.get("id")
        if el_id:
            ids.append(el_id)

        if tag == "text":
            text_nodes += 1
        elif tag == "image":
            image_nodes += 1
        elif tag in ("path", "circle", "rect", "polygon", "polyline", "ellipse", "line"):
            shape_nodes += 1

        if tag == "path":
            d = el.attrib.get("d", "")
            total_path_cmds += len(cmd_re.findall(d))
            high_precision_nums += len(num_re.findall(d))

        if tag == "rect" and not is_ui_glyph and vb:
            rx = el.attrib.get("rx")
            w = el.attrib.get("width")
            if rx and w:
                try:
                    rx_v = float(rx)
                    w_v = float(w)
                    if w_v >= canvas_w * 0.7 and rx_v >= w_v * 0.16:
                        rect_with_rx_large += 1
                except ValueError:
                    pass

        for attr in ("fill", "stroke"):
            val = el.attrib.get(attr, "").strip()
            if val.lower() == "currentcolor":
                uses_current_color = True
            elif val and val.lower() not in ("none", "transparent") and not val.startswith("url("):
                hardcoded_colors.add(val)

        sw = el.attrib.get("stroke-width")
        if sw:
            try:
                sw_v = float(sw.replace("px", ""))
                stroke_val = el.attrib.get("stroke", "").strip()
                if sw_v > 0 and stroke_val and stroke_val.lower() != "none":
                    ratio = sw_v / max(canvas_w, 1.0)
                    if is_ui_glyph and sw_v < 1.0:
                        thin_strokes.append(sw_v)
                    elif (
                        not is_ui_glyph
                        and ratio < 0.015
                        and not stroke_val.startswith("url(")
                        and float(el.attrib.get("stroke-opacity", "1")) > 0.45
                        and float(el.attrib.get("opacity", "1")) > 0.45
                    ):
                        thin_strokes.append(sw_v)
            except ValueError:
                pass

    if shape_nodes == 0:
        fails.append("No drawable vector primitives found inside <svg>.")
    else:
        passes.append(f"Vector primitives: {shape_nodes} shapes, {total_path_cmds} path commands.")

    if text_nodes > 0:
        fails.append(
            f"Found {text_nodes} live <text> node(s). Convert letterforms to explicit <path> geometry so icons render deterministically across OSes."
        )
    else:
        passes.append("Zero live <text> elements (font-independent vector geometry).")

    if image_nodes > 0:
        fails.append(f"Found {image_nodes} embedded raster <image> element(s). Keep icons 100% vector.")

    dup_ids = sorted({x for x in ids if ids.count(x) > 1})
    if dup_ids:
        fails.append(f"Duplicate element IDs found: {', '.join(dup_ids)}")
    elif ids:
        passes.append(f"All {len(ids)} element IDs are unique.")

    if high_precision_nums > 0:
        warns.append(
            f"Found {high_precision_nums} path coordinate(s) with 5+ decimal places. Round to 2 decimals for clean SVG hygiene."
        )
    else:
        passes.append("Clean coordinate precision (no excessive floating-point noise).")

    if rect_with_rx_large > 0:
        warns.append(
            "Detected a large circular-arc <rect rx='...'> container. For Apple/modern app icons, prefer a G2 superellipse path via `icon_kit.py squircle` to avoid curvature pinch."
        )

    if thin_strokes:
        warns.append(
            f"Detected thin full-opacity stroke-width(s) {thin_strokes} that may alias or vanish at 16px."
        )

    if is_ui_glyph:
        if hardcoded_colors and not uses_current_color:
            warns.append(
                f"UI-sized icon ({canvas_w:g}px) uses hardcoded color(s) {sorted(hardcoded_colors)}. Prefer `currentColor` so CSS states drive color."
            )
        elif uses_current_color:
            passes.append("UI glyph properly uses `currentColor`.")

    if total_path_cmds > 260:
        warns.append(
            f"High path complexity ({total_path_cmds} commands). Verify silhouette simplicity and 16px readability."
        )

    file_kb = len(raw.encode("utf-8")) / 1024.0
    if file_kb > 64:
        warns.append(f"Large SVG file size ({file_kb:.1f} KB). Simplify curves or remove unused defs.")
    else:
        passes.append(f"Compact SVG footprint ({file_kb:.2f} KB).")

    return passes, warns, fails


def cmd_audit(args: argparse.Namespace) -> int:
    svg_path = Path(args.input)
    if not svg_path.is_file():
        print(f"ERROR: File not found: {svg_path}", file=sys.stderr)
        return 2

    passes, warns, fails = audit_svg(svg_path)
    print(f"=== Icon Audit: {svg_path} ===")
    for msg in passes:
        print(f"  [PASS] {msg}")
    for msg in warns:
        print(f"  [WARN] {msg}")
    for msg in fails:
        print(f"  [FAIL] {msg}")

    verdict = "FAIL" if fails else ("PASS WITH WARNINGS" if warns else "PASS")
    print(f"\nResult: {verdict} ({len(passes)} pass, {len(warns)} warn, {len(fails)} fail)")
    return 1 if fails else 0


# ---------------------------------------------------------------------------
# 4. Multi-Scale Visual Proof Sheet HTML Generator
# ---------------------------------------------------------------------------

def cmd_sheet(args: argparse.Namespace) -> int:
    svg_path = Path(args.input)
    if not svg_path.is_file():
        print(f"ERROR: File not found: {svg_path}", file=sys.stderr)
        return 2

    svg_text = svg_path.read_text(encoding="utf-8")
    b64 = base64.b64encode(svg_text.encode("utf-8")).decode("ascii")
    data_uri = f"data:image/svg+xml;base64,{b64}"

    grid_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
        f"{build_grid_overlay_group(512.0, args.grid)}</svg>"
    )
    grid_b64 = base64.b64encode(grid_svg.encode("utf-8")).decode("ascii")
    grid_uri = f"data:image/svg+xml;base64,{grid_b64}"

    passes, warns, fails = audit_svg(svg_path)
    audit_badges = []
    for m in fails:
        audit_badges.append(f'<li class="fail">FAIL: {html.escape(m)}</li>')
    for m in warns:
        audit_badges.append(f'<li class="warn">WARN: {html.escape(m)}</li>')
    for m in passes:
        audit_badges.append(f'<li class="pass">PASS: {html.escape(m)}</li>')

    sizes = [16, 24, 32, 48, 64, 128, 256]
    scale_cards = "\n".join(
        f"""<div class="scale-item">
          <div class="scale-box"><img src="{data_uri}" width="{s}" height="{s}" alt="{s}px"/></div>
          <span>{s}px</span>
        </div>"""
        for s in sizes
    )

    title = html.escape(args.title or svg_path.stem)
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Icon Proof Sheet — {title}</title>
<style>
  :root {{
    color-scheme: dark;
    --bg: #0b0d11;
    --card: #13161d;
    --border: rgba(255,255,255,0.08);
    --text: #eef1f6;
    --muted: #8b95a7;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 32px;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--text);
  }}
  .wrap {{ max-width: 1120px; margin: 0 auto; display: grid; gap: 24px; }}
  header {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid var(--border); padding-bottom: 14px; }}
  h1 {{ margin: 0; font-size: 20px; font-weight: 600; letter-spacing: -0.02em; }}
  .sub {{ color: var(--muted); font-size: 13px; }}
  section {{ background: var(--card); border: 1px solid var(--border); border-radius: 16px; padding: 20px 22px; }}
  h2 {{ margin: 0 0 14px; font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }}
  .hero-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }}
  .tile {{
    border-radius: 14px; padding: 26px; display: flex; flex-direction: column;
    align-items: center; justify-content: center; gap: 12px; position: relative;
    border: 1px solid var(--border); min-height: 230px;
  }}
  .tile.light {{ background: #ffffff; color: #111827; }}
  .tile.soft {{ background: #eef0f4; color: #111827; }}
  .tile.dark {{ background: #0a0c10; color: #e5e7eb; }}
  .tile.accent {{ background: #2563eb; color: #ffffff; }}
  .tile .label {{ font-size: 11px; opacity: 0.72; font-weight: 500; }}
  .overlay-stack {{ position: relative; width: 160px; height: 160px; }}
  .overlay-stack img {{ position: absolute; inset: 0; width: 160px; height: 160px; }}
  .scales {{ display: flex; flex-wrap: wrap; align-items: flex-end; gap: 24px; padding: 12px 4px; }}
  .scale-item {{ display: flex; flex-direction: column; align-items: center; gap: 8px; }}
  .scale-box {{
    display: flex; align-items: center; justify-content: center;
    padding: 8px; border-radius: 10px; background: rgba(255,255,255,0.03);
    border: 1px solid var(--border);
  }}
  .scale-item span {{ font-size: 11px; color: var(--muted); font-variant-numeric: tabular-nums; }}
  .tests {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 16px; }}
  .test-box {{
    border-radius: 12px; padding: 20px; display: flex; flex-direction: column;
    align-items: center; gap: 10px; border: 1px solid var(--border);
  }}
  .test-box.light {{ background: #ffffff; color: #111827; }}
  .test-box.dark {{ background: #090b0f; color: #f3f4f6; }}
  .mono-black {{ filter: brightness(0); }}
  .mono-white {{ filter: brightness(0) invert(1); }}
  .gray-value {{ filter: grayscale(100%); }}
  .squint-blur {{ filter: blur(3.2px); }}
  .context-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  .tabbar {{
    background: #1c1f26; border-radius: 10px; padding: 10px 12px;
    display: flex; align-items: center; gap: 10px; border: 1px solid var(--border);
  }}
  .tab {{
    background: #2a2f3a; border-radius: 8px; padding: 6px 12px;
    display: inline-flex; align-items: center; gap: 8px; font-size: 12px; color: #f3f4f6;
  }}
  .dock {{
    background: rgba(255,255,255,0.07); backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.14); border-radius: 18px;
    padding: 10px 18px; display: flex; align-items: center; justify-content: center; gap: 14px;
  }}
  .dock-placeholder {{
    width: 48px; height: 48px; border-radius: 12px;
    background: linear-gradient(180deg, #2b303c, #1a1d26); border: 1px solid rgba(255,255,255,0.08);
  }}
  ul.audit {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; font-size: 12.5px; }}
  ul.audit li {{ padding: 6px 10px; border-radius: 8px; background: rgba(255,255,255,0.03); }}
  ul.audit li.pass {{ color: #6ee7b7; }}
  ul.audit li.warn {{ color: #fcd34d; }}
  ul.audit li.fail {{ color: #fca5a5; background: rgba(239,68,68,0.12); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Icon Proof Sheet — {title}</h1>
    <span class="sub">{html.escape(str(svg_path))}</span>
  </header>

  <section>
    <h2>Surface Contrast & Construction Grid ({html.escape(args.grid)})</h2>
    <div class="hero-grid">
      <div class="tile dark">
        <img src="{data_uri}" width="160" height="160" alt="Dark background"/>
        <span class="label">Dark (#0A0C10)</span>
      </div>
      <div class="tile light">
        <img src="{data_uri}" width="160" height="160" alt="Light background"/>
        <span class="label">Light (#FFFFFF)</span>
      </div>
      <div class="tile soft">
        <img src="{data_uri}" width="160" height="160" alt="Soft neutral"/>
        <span class="label">Soft Neutral (#EEF0F4)</span>
      </div>
      <div class="tile dark">
        <div class="overlay-stack">
          <img src="{data_uri}" alt="Icon with grid"/>
          <img src="{grid_uri}" alt="Construction grid overlay"/>
        </div>
        <span class="label">Keyline / Grid Overlay</span>
      </div>
    </div>
  </section>

  <section>
    <h2>Multi-Scale Legibility Ladder (16px → 256px)</h2>
    <div class="scales">{scale_cards}</div>
  </section>

  <section>
    <h2>Optical Stress Tests (Value, Silhouette & Squint Blur)</h2>
    <div class="tests">
      <div class="test-box light">
        <img src="{data_uri}" width="112" height="112" class="gray-value" alt="Grayscale value"/>
        <span class="label">Luminance / Value Test</span>
      </div>
      <div class="test-box light">
        <img src="{data_uri}" width="112" height="112" class="mono-black" alt="Pure black silhouette"/>
        <span class="label">Pure Black Silhouette</span>
      </div>
      <div class="test-box dark">
        <img src="{data_uri}" width="112" height="112" class="mono-white" alt="Pure white silhouette"/>
        <span class="label">Pure White Silhouette</span>
      </div>
      <div class="test-box dark">
        <img src="{data_uri}" width="112" height="112" class="squint-blur" alt="Squint blur test"/>
        <span class="label">Squint / Blur Test (3.2px)</span>
      </div>
    </div>
  </section>

  <section>
    <h2>Real-World Context (Browser Tab Favicon & Desktop Dock)</h2>
    <div class="context-row">
      <div class="tabbar">
        <div class="tab">
          <img src="{data_uri}" width="16" height="16" alt="16px tab favicon"/>
          <span>{title} — Workspace</span>
        </div>
        <div class="tab" style="opacity:0.55">
          <img src="{data_uri}" width="16" height="16" alt="Inactive tab"/>
          <span>Docs</span>
        </div>
      </div>
      <div class="dock">
        <div class="dock-placeholder"></div>
        <div class="dock-placeholder"></div>
        <img src="{data_uri}" width="54" height="54" alt="Dock icon"/>
        <div class="dock-placeholder"></div>
        <div class="dock-placeholder"></div>
      </div>
    </div>
  </section>

  <section>
    <h2>Automated SVG Audit</h2>
    <ul class="audit">{''.join(audit_badges)}</ul>
  </section>
</div>
</body>
</html>
"""
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(f"Generated visual proof sheet: {out}")
    return 0


# ---------------------------------------------------------------------------
# 5. Multi-Resolution Raster Export
# ---------------------------------------------------------------------------

def cmd_export(args: argparse.Namespace) -> int:
    svg_path = Path(args.input).resolve()
    if not svg_path.is_file():
        print(f"ERROR: File not found: {svg_path}", file=sys.stderr)
        return 2

    out_dir = Path(args.output).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    sizes = [int(s.strip()) for s in args.sizes.split(",") if s.strip()]

    tool = None
    for candidate in ("rsvg-convert", "resvg", "inkscape", "magick", "convert"):
        if shutil.which(candidate):
            tool = candidate
            break

    if not tool:
        print(
            "No local SVG-to-PNG CLI renderer found (checked: rsvg-convert, resvg, inkscape, magick, convert).\n"
            "Install one (e.g. `sudo apt install librsvg2-bin` or `cargo install resvg`) or render via `icon_kit.py sheet`.",
            file=sys.stderr,
        )
        return 1

    stem = svg_path.stem
    for sz in sizes:
        png_out = out_dir / f"{stem}-{sz}.png"
        if tool == "rsvg-convert":
            cmd = [tool, "-w", str(sz), "-h", str(sz), str(svg_path), "-o", str(png_out)]
        elif tool == "resvg":
            cmd = [tool, "-w", str(sz), "-h", str(sz), str(svg_path), str(png_out)]
        elif tool == "inkscape":
            cmd = [tool, str(svg_path), f"--export-width={sz}", f"--export-height={sz}", f"--export-filename={png_out}"]
        else:
            cmd = [tool, "-background", "none", "-resize", f"{sz}x{sz}", str(svg_path), str(png_out)]
        subprocess.run(cmd, check=True)
        print(f"Exported {png_out} ({sz}x{sz}) via {tool}")

    return 0


# ---------------------------------------------------------------------------
# CLI Entrypoint
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Icon Design Architect Toolkit")
    sub = p.add_subparsers(dest="command", required=True)

    sp_sq = sub.add_parser("squircle", help="Generate G2 superellipse SVG path")
    sp_sq.add_argument("--size", type=float, default=1024.0, help="Canvas size (default: 1024)")
    sp_sq.add_argument("--inset", type=float, default=64.0, help="Margin inset from edge (default: 64)")
    sp_sq.add_argument("--n", type=float, default=5.0, help="Superellipse exponent (default: 5.0)")
    sp_sq.add_argument("--samples", type=int, default=32, help="Control point samples (default: 32)")
    sp_sq.add_argument("--svg", action="store_true", help="Output full standalone <svg> instead of raw d path")
    sp_sq.set_defaults(func=cmd_squircle)

    sp_gr = sub.add_parser("grid", help="Generate construction grid SVG")
    sp_gr.add_argument("--size", type=float, default=512.0, help="Canvas size (default: 512)")
    sp_gr.add_argument("--kind", choices=["keyline", "golden", "isometric", "all"], default="keyline")
    sp_gr.add_argument("-o", "--output", help="Optional output SVG path")
    sp_gr.set_defaults(func=cmd_grid)

    sp_au = sub.add_parser("audit", help="Audit SVG icon hygiene and optical thresholds")
    sp_au.add_argument("input", help="Path to SVG file")
    sp_au.set_defaults(func=cmd_audit)

    sp_sh = sub.add_parser("sheet", help="Generate HTML multi-scale visual proof sheet")
    sp_sh.add_argument("input", help="Path to SVG file")
    sp_sh.add_argument("-o", "--output", required=True, help="Output HTML path")
    sp_sh.add_argument("--grid", choices=["keyline", "golden", "isometric", "all"], default="keyline")
    sp_sh.add_argument("--title", help="Custom title for proof sheet")
    sp_sh.set_defaults(func=cmd_sheet)

    sp_ex = sub.add_parser("export", help="Export PNGs at multiple sizes")
    sp_ex.add_argument("input", help="Path to SVG file")
    sp_ex.add_argument("-o", "--output", required=True, help="Output directory")
    sp_ex.add_argument("--sizes", default="16,32,64,128,256,512,1024", help="Comma-separated sizes")
    sp_ex.set_defaults(func=cmd_export)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
