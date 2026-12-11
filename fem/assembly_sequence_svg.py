#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Generate simple SVG assembly drawings for lid/trough insertion.

Outputs:
- output/assembly/lid_trough_assembly_sequence_v<VERSION>.svg
- output/assembly/lid_trough_snap_detail_v<VERSION>.svg
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import trimesh

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fem.lid_trough_assembly import Geometry, analyze
from scripts.cad_params import load_profile_params, version_slug


def mm_to_svg(points, origin_x, origin_y, scale):
    out = []
    for x, z in points:
        sx = origin_x + scale * x
        sy = origin_y - scale * z
        out.append(f"{sx:.1f},{sy:.1f}")
    return " ".join(out)


def transform_xz(points, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm):
    theta = math.radians(angle_deg)
    c = math.cos(theta)
    s = math.sin(theta)
    out = []
    for x, z in points:
        xr = x - pivot_x
        zr = z - pivot_z
        xt = c * xr + s * zr + pivot_x + dx_mm
        zt = -s * xr + c * zr + pivot_z + dz_mm
        out.append((xt, zt))
    return out


def trough_shapes(geom: Geometry, profile: str = "mjf"):
    body_half = geom.size_x / 2.0
    cavity_half = geom.cavity_x / 2.0
    rabbet_half = cavity_half + geom.shelf_w
    hook_pocket_outer = -(cavity_half + geom.hook_slot_depth)
    hook_lead_outer = -(cavity_half + geom.hook_slot_lead_depth)

    outer = [(-body_half, 0.0), (body_half, 0.0), (body_half, geom.size_z), (-body_half, geom.size_z)]
    cavity_main = [
        (-cavity_half, geom.floor),
        (cavity_half, geom.floor),
        (cavity_half, geom.arm_top_z),
        (-cavity_half, geom.arm_top_z),
    ]
    cavity_rabbet = [
        (-rabbet_half, geom.arm_top_z),
        (rabbet_half, geom.arm_top_z),
        (rabbet_half, geom.size_z),
        (-rabbet_half, geom.size_z),
    ]
    if profile == "eco":
        p = load_profile_params("eco")
        nose_flat = float(p.get("hook_rail_nose_flat", 0.32))
        roof_start_z = geom.hook_nose_bottom_z + nose_flat + geom.hook_slot_roof_clearance
        roof_end_z = roof_start_z + (hook_lead_outer - hook_pocket_outer)
        hook_pocket = [
            (hook_pocket_outer, geom.hook_slot_bottom_z),
            (-cavity_half, geom.hook_slot_bottom_z),
            (-cavity_half, roof_end_z),
            (hook_lead_outer, roof_end_z),
            (hook_pocket_outer, roof_start_z),
        ]
        hook_lead = [
            (hook_lead_outer, roof_end_z),
            (-cavity_half, roof_end_z),
            (-cavity_half, geom.arm_top_z),
            (hook_lead_outer, geom.arm_top_z),
        ]
    else:
        hook_pocket = [
            (hook_pocket_outer, geom.hook_slot_bottom_z),
            (-cavity_half, geom.hook_slot_bottom_z),
            (-cavity_half, geom.hook_slot_roof_z),
            (hook_pocket_outer, geom.hook_slot_roof_z),
        ]
        hook_lead = [
            (hook_lead_outer, geom.hook_slot_roof_z),
            (-cavity_half, geom.hook_slot_roof_z),
            (-cavity_half, geom.arm_top_z),
            (hook_lead_outer, geom.arm_top_z),
        ]
    snap_slot = [
        (cavity_half, geom.slot_z_min),
        (body_half, geom.slot_z_min),
        (body_half, geom.slot_z_max),
        (cavity_half, geom.slot_z_max),
    ]
    return outer, cavity_main, cavity_rabbet, hook_pocket, hook_lead, snap_slot


def lid_outline(geom: Geometry, profile: str = "mjf"):
    lid_half = geom.lid_x / 2.0
    cavity_half = geom.cavity_x / 2.0
    hook_capture_x = -lid_half + geom.hook_rail_capture
    hook_depth_x = -lid_half + geom.hook_rail_depth
    hook_nose_x = -lid_half - geom.hook_nose_outboard
    arm_inner_x = cavity_half - geom.hook_arm
    arm_outer_x = cavity_half
    snap_lip_x = cavity_half + geom.hook_protr

    slab = [
        (-lid_half, geom.arm_top_z),
        (lid_half, geom.arm_top_z),
        (lid_half, geom.size_z),
        (-lid_half, geom.size_z),
    ]
    if profile == "eco":
        p = load_profile_params("eco")
        nose_flat = float(p.get("hook_rail_nose_flat", 0.32))
        hook = [
            (hook_capture_x, geom.arm_top_z),
            (hook_depth_x, geom.arm_top_z),
            (hook_depth_x, geom.hook_nose_bottom_z),
            (hook_nose_x, geom.hook_nose_bottom_z),
            (hook_nose_x, geom.hook_nose_bottom_z + nose_flat),
            (hook_capture_x, geom.hook_nose_top_z),
        ]
    else:
        hook_nose_cham_x = hook_nose_x + geom.hook_tip_cham
        hook_nose_cham_z = geom.hook_nose_bottom_z + geom.hook_tip_cham
        hook = [
            (hook_capture_x, geom.arm_top_z),
            (hook_depth_x, geom.arm_top_z),
            (hook_depth_x, geom.hook_nose_bottom_z),
            (hook_nose_cham_x, geom.hook_nose_bottom_z),
            (hook_nose_x, hook_nose_cham_z),
            (hook_capture_x, geom.hook_nose_top_z),
        ]
    snap = [
        (arm_inner_x, geom.arm_top_z),
        (arm_outer_x, geom.arm_top_z),
        (arm_outer_x, geom.arm_tip_z),
        (snap_lip_x, geom.catch_z_min),
        (snap_lip_x, geom.catch_z_max),
        (arm_outer_x, geom.release_top_z),
        (arm_outer_x, geom.arm_top_z),
    ]
    return slab, hook, snap


def svg_header(width, height):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        "  <defs>\n"
        '    <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">\n'
        '      <path d="M0,0 L10,5 L0,10 z" fill="#111827"/>\n'
        "    </marker>\n"
        "  </defs>\n"
    )


def draw_trough(panel_x, panel_y, scale, geom: Geometry, profile: str = "mjf"):
    outer, cavity_main, cavity_rabbet, hook_pocket, hook_lead, snap_slot = trough_shapes(geom, profile)
    items = []
    items.append(
        f'  <polygon points="{mm_to_svg(outer, panel_x, panel_y, scale)}" '
        'fill="#d1d5db" stroke="#4b5563" stroke-width="2"/>\n'
    )
    for void in (cavity_main, cavity_rabbet, hook_pocket, hook_lead, snap_slot):
        items.append(
            f'  <polygon points="{mm_to_svg(void, panel_x, panel_y, scale)}" '
            'fill="#ffffff" stroke="#9ca3af" stroke-width="1.5"/>\n'
        )
    return "".join(items)


def draw_lid(panel_x, panel_y, scale, geom: Geometry, angle_deg, dx_mm, dz_mm, opacity="0.92", profile: str = "mjf"):
    slab, hook, snap = lid_outline(geom, profile)
    pivot_x = geom.hook_pivot[0]
    pivot_z = geom.hook_pivot[2]
    if profile == "eco":
        fills = ("#34d399", "#10b981", "#059669")
        stroke = "#047857"
    else:
        fills = ("#60a5fa", "#3b82f6", "#2563eb")
        stroke = "#1d4ed8"
    items = []
    for poly, fill in (
        (transform_xz(slab, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[0]),
        (transform_xz(hook, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[1]),
        (transform_xz(snap, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[2]),
    ):
        items.append(
            f'  <polygon points="{mm_to_svg(poly, panel_x, panel_y, scale)}" '
            f'fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="2"/>\n'
        )
    return "".join(items)


def generate_sequence_svg(out_path: Path, geom: Geometry, angle_deg: float, dx_mm: float, dz_mm: float, lift_mm: float, snap_mm: float, profile: str = "mjf"):
    width = 1140
    is_eco = profile == "eco"
    height = 465 if is_eco else 420
    scale = 4.6
    panel_y = 360 if is_eco else 315
    box_h = 345 if is_eco else 300
    panel_xs = [165, 540, 915]
    svg = [svg_header(width, height)]
    svg.append(f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n')
    svg.append(f'  <text x="28" y="36" font-family="Arial, Helvetica, sans-serif" font-size="26" fill="#111827">Deckelmontage v{geom.version}</text>\n')
    svg.append('  <text x="28" y="62" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">Passive -X-Hakenleiste zuerst einhängen, dann nach unten rotieren, zuletzt +X-Schnapperseite drücken.</text>\n')

    for x in (20, 395, 770):
        svg.append(f'  <rect x="{x}" y="80" width="350" height="{box_h}" rx="14" fill="#f8fafc" stroke="#cbd5e1"/>\n')

    pocket_note = (
        "Zweistufige 45°-Tasche führt den Haken komplett supportfrei."
        if profile == "eco"
        else "Zweistufige Tasche führt den Haken ohne sichtbare Eckfreistiche."
    )

    # Step 1
    svg.append('  <text x="38" y="108" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700" fill="#111827">1. Passive Seite zuerst einfädeln</text>\n')
    svg.append(draw_trough(panel_xs[0], panel_y, scale, geom, profile))
    svg.append(draw_lid(panel_xs[0], panel_y, scale, geom, angle_deg, dx_mm, dz_mm + 3.0, profile=profile))
    svg.append('  <line x1="128" y1="140" x2="185" y2="185" stroke="#111827" stroke-width="2.5" marker-end="url(#arrow)"/>\n')
    svg.append('  <text x="44" y="158" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">-X-Hakenleiste in die Tasche führen.</text>\n')
    svg.append(f'  <text x="44" y="176" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">{pocket_note}</text>\n')

    # Step 2
    svg.append('  <text x="414" y="108" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700" fill="#111827">2. Um die Hakenlinie nach unten rotieren</text>\n')
    svg.append(draw_trough(panel_xs[1], panel_y, scale, geom, profile))
    svg.append(draw_lid(panel_xs[1], panel_y, scale, geom, angle_deg, dx_mm, dz_mm, profile=profile))
    svg.append('  <path d="M465,153 C520,118 590,118 638,165" fill="none" stroke="#111827" stroke-width="2.5" marker-end="url(#arrow)"/>\n')
    svg.append(f'  <text x="418" y="158" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">Gefundene Hook-first-Lage: {angle_deg:.0f}°, +X-Kante ~{lift_mm:.1f} mm höher.</text>\n')
    svg.append('  <text x="418" y="176" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">Diese Lage ist jetzt ohne harte Kollision erreichbar.</text>\n')

    # Step 3
    svg.append('  <text x="789" y="108" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="700" fill="#111827">3. Schnapperseite nach unten drücken</text>\n')
    svg.append(draw_trough(panel_xs[2], panel_y, scale, geom, profile))
    svg.append(draw_lid(panel_xs[2], panel_y, scale, geom, 0.0, 0.0, 0.0, profile=profile))
    svg.append('  <line x1="1030" y1="124" x2="1030" y2="170" stroke="#111827" stroke-width="2.5" marker-end="url(#arrow)"/>\n')
    svg.append('  <text x="792" y="158" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">Auf der +X-Seite nach unten drücken.</text>\n')
    svg.append(f'  <text x="792" y="176" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">Beide Schnapper federn beim Schließen elastisch ~{snap_mm:.1f} mm ein.</text>\n')
    svg.append('  <text x="792" y="194" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#374151">Danach rasten sie hörbar in die Slots ein.</text>\n')

    svg.append("</svg>\n")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("".join(svg), encoding="utf-8")


def generate_snap_detail_svg(out_path: Path, geom: Geometry, snap_mm: float, profile: str = "mjf"):
    width = 640
    height = 310 if profile == "eco" else 300
    scale = 7.5
    origin_x = 180
    origin_y = 302 if profile == "eco" else 292
    svg = [svg_header(width, height)]
    svg.append(f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n')
    title_suffix = f" (v{geom.version})" if profile == "eco" else ""
    svg.append(f'  <text x="24" y="34" font-family="Arial, Helvetica, sans-serif" font-size="24" fill="#111827">Detail: aktive Schnapperseite{title_suffix}</text>\n')
    svg.append('  <text x="24" y="58" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">Schnittprinzip im X-Z: starre Trogwand, elastische Rastnase am Deckel.</text>\n')

    # Right wall with slot
    body_half = geom.size_x / 2.0
    cavity_half = geom.cavity_x / 2.0
    wall_z0 = 18.0 if profile == "eco" else 20.0
    wall = [(cavity_half, wall_z0), (body_half, wall_z0), (body_half, geom.arm_top_z), (cavity_half, geom.arm_top_z)]
    slot = [
        (cavity_half, geom.slot_z_min),
        (body_half, geom.slot_z_min),
        (body_half, geom.slot_z_max),
        (cavity_half, geom.slot_z_max),
    ]
    svg.append(f'  <polygon points="{mm_to_svg(wall, origin_x, origin_y, scale)}" fill="#d1d5db" stroke="#4b5563" stroke-width="2"/>\n')
    svg.append(f'  <polygon points="{mm_to_svg(slot, origin_x, origin_y, scale)}" fill="#ffffff" stroke="#9ca3af" stroke-width="1.5"/>\n')

    # Open-position tab and closed-position tab
    _, _, open_tab = lid_outline(geom, profile)
    closed_tab = [(x - snap_mm, z) for x, z in open_tab]
    if profile == "eco":
        open_fill, open_stroke = "#6ee7b7", "#059669"
        closed_fill, closed_stroke = "#34d399", "#047857"
        color_open_txt, color_closed_txt = "Hellgrün gestrichelt", "Grün"
    else:
        open_fill, open_stroke = "#93c5fd", "#2563eb"
        closed_fill, closed_stroke = "#60a5fa", "#1d4ed8"
        color_open_txt, color_closed_txt = "Hellblau gestrichelt", "Blau"

    svg.append(f'  <polygon points="{mm_to_svg(open_tab, origin_x, origin_y, scale)}" fill="{open_fill}" fill-opacity="0.35" stroke="{open_stroke}" stroke-width="2" stroke-dasharray="6 4"/>\n')
    svg.append(f'  <polygon points="{mm_to_svg(closed_tab, origin_x, origin_y, scale)}" fill="{closed_fill}" fill-opacity="0.90" stroke="{closed_stroke}" stroke-width="2"/>\n')

    arrow_y = 195 if profile == "eco" else 136
    svg.append(f'  <line x1="347" y1="{arrow_y}" x2="305" y2="{arrow_y}" stroke="#111827" stroke-width="2.5" marker-end="url(#arrow)"/>\n')
    svg.append(f'  <text x="362" y="{arrow_y + 5}" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">Elastische X-Auslenkung ~{snap_mm:.1f} mm</text>\n')
    svg.append(f'  <text x="24" y="96" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">{color_open_txt}: freie Rastnase vor Kontakt</text>\n')
    svg.append(f'  <text x="24" y="116" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">{color_closed_txt}: eingefederte Rastnase während des Eindrückens</text>\n')
    svg.append('  <text x="24" y="136" font-family="Arial, Helvetica, sans-serif" font-size="14" fill="#374151">Nach der Slotkante springt die Nase wieder nach außen.</text>\n')
    svg.append("</svg>\n")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("".join(svg), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate SVG assembly drawings.")
    parser.add_argument("--profile", choices=("mjf", "eco"), default="mjf")
    args = parser.parse_args()

    root = ROOT
    stl_dir = root / ("output/eco/STL" if args.profile == "eco" else "output/STL")
    lid_mesh = trimesh.load_mesh(stl_dir / "lid.stl", force="mesh")
    trough_mesh = trimesh.load_mesh(stl_dir / "trough.stl", force="mesh")
    geom = Geometry.from_profile(args.profile)
    result = analyze(lid_mesh, trough_mesh, geom, penetration_tol_mm=0.15)

    out_dir = root / ("output/eco/assembly" if args.profile == "eco" else "output/assembly")
    slug = version_slug(geom.version)
    generate_sequence_svg(
        out_dir / f"lid_trough_assembly_sequence_v{slug}.svg",
        geom=geom,
        angle_deg=result.best_pose.angle_deg,
        dx_mm=result.best_pose.dx_mm,
        dz_mm=result.best_pose.dz_mm,
        lift_mm=result.best_pose.plus_edge_lift_mm,
        snap_mm=max(0.0, result.closing_path.snap_max_interference_mm),
        profile=args.profile,
    )
    generate_snap_detail_svg(
        out_dir / f"lid_trough_snap_detail_v{slug}.svg",
        geom=geom,
        snap_mm=max(0.0, result.closing_path.snap_max_interference_mm),
        profile=args.profile,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
