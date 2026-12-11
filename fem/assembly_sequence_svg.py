#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Generate clean, overlap-free X-Z section SVG assembly drawings.

Outputs:
- MJF profile:
  - output/assembly/lid_trough_assembly_sequence_v<VERSION>.svg
  - output/assembly/lid_trough_snap_detail_v<VERSION>.svg
- FDM Eco profile (--profile eco):
  - output/eco/assembly/lid_trough_assembly_sequence_v<VERSION>.svg
  - output/eco/assembly/lid_trough_snap_detail_v<VERSION>.svg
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

from fem.lid_trough_assembly import Geometry, analyze, load_lid_in_assembly_pose
from scripts.cad_params import load_profile_params, profile_stl_paths, version_slug


def mm_to_svg(points: list[tuple[float, float]], origin_x: float, origin_y: float, scale: float) -> str:
    return " ".join(f"{origin_x + scale * x:.1f},{origin_y - scale * z:.1f}" for x, z in points)


def pt_to_svg(x: float, z: float, origin_x: float, origin_y: float, scale: float) -> tuple[float, float]:
    return origin_x + scale * x, origin_y - scale * z


def transform_xz(
    points: list[tuple[float, float]],
    pivot_x: float,
    pivot_z: float,
    angle_deg: float,
    dx_mm: float,
    dz_mm: float,
) -> list[tuple[float, float]]:
    theta = math.radians(angle_deg)
    c = math.cos(theta)
    s = math.sin(theta)
    out: list[tuple[float, float]] = []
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


def svg_header(width: int, height: int) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        "  <defs>\n"
        '    <marker id="arrow" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">\n'
        '      <path d="M0,0.5 L8.5,4.5 L0,8.5 z" fill="#0f172a"/>\n'
        "    </marker>\n"
        '    <marker id="arrow-accent" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">\n'
        '      <path d="M0,0.5 L8.5,4.5 L0,8.5 z" fill="#0284c7"/>\n'
        "    </marker>\n"
        '    <pattern id="pellets" width="10" height="10" patternUnits="userSpaceOnUse">\n'
        '      <rect width="10" height="10" fill="#e2e8f0"/>\n'
        '      <circle cx="3" cy="3" r="1.7" fill="#64748b" fill-opacity="0.45"/>\n'
        '      <circle cx="8" cy="7.5" r="1.7" fill="#475569" fill-opacity="0.45"/>\n'
        "    </pattern>\n"
        "  </defs>\n"
    )


def draw_bed_interior(
    panel_x: float,
    panel_y: float,
    scale: float,
    geom: Geometry,
    profile: str,
    annotate_layers: bool = False,
) -> str:
    p = load_profile_params(profile)
    fleece_thk = float(p.get("fleece_thk", 3.0))
    tie_h = float(p["anti_bulge_tie_height_z"])
    tie_gap = float(p["anti_bulge_tie_lid_gap"])
    tie_top_z = geom.arm_top_z - tie_gap
    tie_z0 = tie_top_z - tie_h
    gusset = float(p.get("anti_bulge_tie_gusset", 0.0))

    cav_half = geom.cavity_x / 2.0
    pad_margin = 0.35
    top_pad_right = cav_half - geom.hook_arm - 0.6
    top_pad_left = -cav_half + 2.4

    bot_fleece = [
        (-cav_half + pad_margin, geom.floor + 0.15),
        (cav_half - pad_margin, geom.floor + 0.15),
        (cav_half - pad_margin, geom.floor + fleece_thk),
        (-cav_half + pad_margin, geom.floor + fleece_thk),
    ]
    fill_top_z = max(tie_top_z + 1.0, geom.arm_top_z - fleece_thk - 0.55)
    carbon_bed = [
        (-cav_half + pad_margin, geom.floor + fleece_thk + 0.2),
        (cav_half - pad_margin, geom.floor + fleece_thk + 0.2),
        (cav_half - pad_margin, fill_top_z),
        (-cav_half + pad_margin, fill_top_z),
    ]
    tie_bar = [
        (-cav_half, tie_z0),
        (cav_half, tie_z0),
        (cav_half, tie_top_z),
        (-cav_half, tie_top_z),
    ]
    top_fleece = [
        (top_pad_left, fill_top_z + 0.20),
        (top_pad_right, fill_top_z + 0.20),
        (top_pad_right, fill_top_z + 0.20 + fleece_thk),
        (top_pad_left, fill_top_z + 0.20 + fleece_thk),
    ]

    items: list[str] = []
    items.append(
        f'  <polygon points="{mm_to_svg(carbon_bed, panel_x, panel_y, scale)}" '
        'fill="url(#pellets)" stroke="#cbd5e1" stroke-width="1"/>\n'
    )
    for pad in (bot_fleece, top_fleece):
        items.append(
            f'  <polygon points="{mm_to_svg(pad, panel_x, panel_y, scale)}" '
            'fill="#f8fafc" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 2"/>\n'
        )
    if gusset > 0.0:
        for sign in (-1.0, 1.0):
            wx = sign * cav_half
            tx = sign * (cav_half - gusset)
            tri = [(wx, tie_z0 - gusset), (wx, tie_z0), (tx, tie_z0)]
            items.append(
                f'  <polygon points="{mm_to_svg(tri, panel_x, panel_y, scale)}" '
                'fill="#cbd5e1" fill-opacity="0.78" stroke="#64748b" stroke-width="1"/>\n'
            )
    items.append(
        f'  <polygon points="{mm_to_svg(tie_bar, panel_x, panel_y, scale)}" '
        'fill="#cbd5e1" fill-opacity="0.90" stroke="#475569" stroke-width="1.2"/>\n'
    )

    if annotate_layers:
        upper_bed_mid_z = (tie_top_z + fill_top_z) / 2.0
        lower_bed_mid_z = (geom.floor + fleece_thk + tie_z0) / 2.0
        _, y_bed = pt_to_svg(0.0, upper_bed_mid_z, panel_x, panel_y, scale)
        _, y_tie_note = pt_to_svg(0.0, lower_bed_mid_z, panel_x, panel_y, scale)
        _, y_top_fleece = pt_to_svg(0.0, fill_top_z + 0.20 + fleece_thk / 2.0, panel_x, panel_y, scale)
        _, y_bot_fleece = pt_to_svg(0.0, geom.floor + fleece_thk / 2.0, panel_x, panel_y, scale)
        items.append(
            f'  <rect x="{panel_x - 76:.1f}" y="{y_bed - 10.5:.1f}" width="152" height="19" rx="4" '
            'fill="#ffffff" fill-opacity="0.90" stroke="#cbd5e1" stroke-width="0.8"/>\n'
        )
        items.append(
            f'  <text x="{panel_x:.1f}" y="{y_bed + 3:.1f}" text-anchor="middle" '
            'font-family="Arial, Helvetica, sans-serif" font-size="11" font-weight="600" fill="#1e293b">'
            "Aktivkohle-Schüttung</text>\n"
        )
        items.append(
            f'  <rect x="{panel_x - 80:.1f}" y="{y_tie_note - 9.5:.1f}" width="160" height="17" rx="4" '
            'fill="#ffffff" fill-opacity="0.86" stroke="#cbd5e1" stroke-width="0.8"/>\n'
        )
        items.append(
            f'  <text x="{panel_x:.1f}" y="{y_tie_note + 2.5:.1f}" text-anchor="middle" '
            'font-family="Arial, Helvetica, sans-serif" font-size="9.5" fill="#475569">'
            "Querstege (Kavitätsmitte)</text>\n"
        )
        items.append(
            f'  <text x="{panel_x:.1f}" y="{y_top_fleece + 3.5:.1f}" text-anchor="middle" '
            'font-family="Arial, Helvetica, sans-serif" font-size="9.5" fill="#334155">'
            "3 mm Obervlies (direkt auf Kohle)</text>\n"
        )
        items.append(
            f'  <text x="{panel_x:.1f}" y="{y_bot_fleece + 3.5:.1f}" text-anchor="middle" '
            'font-family="Arial, Helvetica, sans-serif" font-size="9.5" fill="#334155">'
            "3 mm Bodenvlies</text>\n"
        )
    return "".join(items)


def draw_trough(panel_x: float, panel_y: float, scale: float, geom: Geometry, profile: str = "mjf") -> str:
    outer, cavity_main, cavity_rabbet, hook_pocket, hook_lead, snap_slot = trough_shapes(geom, profile)
    items = [
        f'  <polygon points="{mm_to_svg(outer, panel_x, panel_y, scale)}" '
        'fill="#cbd5e1" stroke="#475569" stroke-width="2"/>\n'
    ]
    for void in (cavity_main, cavity_rabbet, hook_pocket, hook_lead, snap_slot):
        items.append(
            f'  <polygon points="{mm_to_svg(void, panel_x, panel_y, scale)}" '
            'fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8"/>\n'
        )
    # Re-stroke inner cavity boundary crisply
    for void in (cavity_main, hook_pocket, snap_slot):
        items.append(
            f'  <polygon points="{mm_to_svg(void, panel_x, panel_y, scale)}" '
            'fill="none" stroke="#64748b" stroke-width="1.3"/>\n'
        )
    return "".join(items)


def draw_lid(
    panel_x: float,
    panel_y: float,
    scale: float,
    geom: Geometry,
    angle_deg: float,
    dx_mm: float,
    dz_mm: float,
    opacity: str = "0.94",
    profile: str = "mjf",
) -> str:
    slab, hook, snap = lid_outline(geom, profile)
    pivot_x = float(geom.hook_pivot[0])
    pivot_z = float(geom.hook_pivot[2])
    if profile == "eco":
        fills = ("#34d399", "#10b981", "#059669")
        stroke = "#047857"
    else:
        fills = ("#60a5fa", "#3b82f6", "#2563eb")
        stroke = "#1d4ed8"
    items: list[str] = []
    for poly, fill in (
        (transform_xz(slab, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[0]),
        (transform_xz(hook, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[1]),
        (transform_xz(snap, pivot_x, pivot_z, angle_deg, dx_mm, dz_mm), fills[2]),
    ):
        items.append(
            f'  <polygon points="{mm_to_svg(poly, panel_x, panel_y, scale)}" '
            f'fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.8"/>\n'
        )
    return "".join(items)


def generate_sequence_svg(
    out_path: Path,
    geom: Geometry,
    angle_deg: float,
    dx_mm: float,
    dz_mm: float,
    lift_mm: float,
    snap_mm: float,
    profile: str = "mjf",
) -> None:
    width = 1200
    height = 530
    scale = 4.4
    card_w = 372
    card_xs = [20, 414, 808]
    panel_xs = [cx + card_w / 2.0 for cx in card_xs]
    panel_y = 412.0

    variant_label = "FDM-Eco PLA/PLA+" if profile == "eco" else "MJF PA12"
    badge_bg = "#059669" if profile == "eco" else "#2563eb"

    svg = [svg_header(width, height)]
    svg.append(f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n')
    svg.append(
        f'  <text x="24" y="36" font-family="Arial, Helvetica, sans-serif" font-size="24" '
        f'font-weight="700" fill="#0f172a">Montagesequenz im X-Z-Schnitt · v{geom.version} ({variant_label})</text>\n'
    )
    svg.append(
        '  <text x="24" y="60" font-family="Arial, Helvetica, sans-serif" font-size="13.5" fill="#475569">'
        "Kassette stehend befüllt (Bodenvlies → Aktivkohle über Mittel-Querstege → Obervlies), danach Deckel werkzeuglos schließen."
        "</text>\n"
    )

    steps_meta = [
        (
            "1",
            "Passive -X-Seite einfädeln",
            "-X-Hakenleiste schräg in die obere Taschenführung setzen.",
            "Zweistufige 45°-Tasche (100 % supportfrei)."
            if profile == "eco"
            else "Zweistufige Tasche mit 0.80-mm-Retentionslippe.",
        ),
        (
            "2",
            "Um Hakenlinie herunterkippen",
            f"Eingehakte Kipplage ({angle_deg:.0f}°, +X-Rand ~{lift_mm:.1f} mm offen).",
            "Schwenkbewegung ohne harte Bauteilkollision.",
        ),
        (
            "3",
            "+X-Schnapper einrasten",
            f"Rechte Seite drücken: Rastnasen federn ~{snap_mm:.1f} mm ein",
            "und schnappen bündig in die +X-Außenschlitze.",
        ),
    ]

    for idx, (num, title, line1, line2) in enumerate(steps_meta):
        cx = card_xs[idx]
        px = panel_xs[idx]
        # Card frame, header divider, and footer caption box
        svg.append(
            f'  <rect x="{cx}" y="82" width="{card_w}" height="428" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>\n'
        )
        svg.append(f'  <circle cx="{cx + 26}" cy="108" r="12" fill="{badge_bg}"/>\n')
        svg.append(
            f'  <text x="{cx + 26}" y="112.5" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="13" font-weight="700" fill="#ffffff">{num}</text>\n'
        )
        svg.append(
            f'  <text x="{cx + 46}" y="113" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="16" font-weight="700" fill="#0f172a">{title}</text>\n'
        )
        svg.append(f'  <line x1="{cx + 14}" y1="132" x2="{cx + card_w - 14}" y2="132" stroke="#e2e8f0" stroke-width="1.2"/>\n')
        svg.append(
            f'  <rect x="{cx + 10}" y="434" width="{card_w - 20}" height="66" rx="9" fill="#ffffff" stroke="#e2e8f0"/>\n'
        )
        svg.append(
            f'  <text x="{cx + 22}" y="458" font-family="Arial, Helvetica, sans-serif" font-size="12.5" fill="#1e293b">{line1}</text>\n'
        )
        svg.append(
            f'  <text x="{cx + 22}" y="479" font-family="Arial, Helvetica, sans-serif" font-size="12.5" fill="#475569">{line2}</text>\n'
        )
        # Subtle axis orientation tags (-X / +X) below trough base
        svg.append(
            f'  <text x="{px - 142:.1f}" y="{panel_y + 15:.1f}" font-family="Arial, Helvetica, sans-serif" '
            'font-size="10.5" font-weight="600" fill="#64748b">-X (Haken)</text>\n'
        )
        svg.append(
            f'  <text x="{px + 142:.1f}" y="{panel_y + 15:.1f}" text-anchor="end" font-family="Arial, Helvetica, sans-serif" '
            'font-size="10.5" font-weight="600" fill="#64748b">+X (2× Schnapper)</text>\n'
        )

    # Panel 1 drawing: vertical entry into hook pocket (clean arrow in open air on -X)
    svg.append(draw_trough(panel_xs[0], panel_y, scale, geom, profile))
    svg.append(draw_bed_interior(panel_xs[0], panel_y, scale, geom, profile, annotate_layers=False))
    svg.append(draw_lid(panel_xs[0], panel_y, scale, geom, angle_deg, dx_mm, dz_mm + 2.8, profile=profile))
    ax1_x, ax1_y0 = pt_to_svg(-27.0, 50.0, panel_xs[0], panel_y, scale)
    _, ax1_y1 = pt_to_svg(-27.0, 42.5, panel_xs[0], panel_y, scale)
    svg.append(
        f'  <line x1="{ax1_x:.1f}" y1="{ax1_y0:.1f}" x2="{ax1_x:.1f}" y2="{ax1_y1:.1f}" '
        'stroke="#0f172a" stroke-width="2.3" marker-end="url(#arrow)"/>\n'
    )

    # Panel 2 drawing: hooked rotation downward (curved arrow in open air above lid)
    svg.append(draw_trough(panel_xs[1], panel_y, scale, geom, profile))
    svg.append(draw_bed_interior(panel_xs[1], panel_y, scale, geom, profile, annotate_layers=False))
    svg.append(draw_lid(panel_xs[1], panel_y, scale, geom, angle_deg, dx_mm, dz_mm, profile=profile))
    arc_top_z = 55.5 if profile == "eco" else 52.5
    arc_end_z = 48.0 if profile == "eco" else 44.5
    arc_x0, arc_y0 = pt_to_svg(-2.0, arc_top_z, panel_xs[1], panel_y, scale)
    arc_xm, arc_ym = pt_to_svg(12.0, arc_top_z - 1.0, panel_xs[1], panel_y, scale)
    arc_x1, arc_y1 = pt_to_svg(17.0, arc_end_z, panel_xs[1], panel_y, scale)
    svg.append(
        f'  <path d="M{arc_x0:.1f},{arc_y0:.1f} Q{arc_xm:.1f},{arc_ym:.1f} {arc_x1:.1f},{arc_y1:.1f}" '
        'fill="none" stroke="#0f172a" stroke-width="2.3" marker-end="url(#arrow)"/>\n'
    )

    # Panel 3 drawing: closed & locked + labeled internal filter sandwich
    svg.append(draw_trough(panel_xs[2], panel_y, scale, geom, profile))
    svg.append(draw_bed_interior(panel_xs[2], panel_y, scale, geom, profile, annotate_layers=True))
    svg.append(draw_lid(panel_xs[2], panel_y, scale, geom, 0.0, 0.0, 0.0, profile=profile))
    p3_x, p3_y0 = pt_to_svg(27.5, 49.5, panel_xs[2], panel_y, scale)
    _, p3_y1 = pt_to_svg(27.5, 41.8, panel_xs[2], panel_y, scale)
    svg.append(
        f'  <line x1="{p3_x:.1f}" y1="{p3_y0:.1f}" x2="{p3_x:.1f}" y2="{p3_y1:.1f}" '
        'stroke="#0f172a" stroke-width="2.3" marker-end="url(#arrow)"/>\n'
    )
    svg.append(
        f'  <text x="{p3_x - 8:.1f}" y="{p3_y0 + 4:.1f}" text-anchor="end" '
        'font-family="Arial, Helvetica, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Klick</text>\n'
    )

    svg.append("</svg>\n")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("".join(svg), encoding="utf-8")


def generate_snap_detail_svg(out_path: Path, geom: Geometry, snap_mm: float, profile: str = "mjf") -> None:
    width = 880
    height = 350
    scale = 10.5 if profile == "mjf" else 9.0
    # Center the +X wall neatly inside right viewport x=[494..856], y=[80..326]
    body_half = geom.size_x / 2.0
    cavity_half = geom.cavity_x / 2.0
    origin_x = 656.0 - scale * cavity_half
    origin_y = 102.0 + scale * geom.size_z

    if profile == "eco":
        open_fill, open_stroke = "#6ee7b7", "#059669"
        closed_fill, closed_stroke = "#34d399", "#047857"
        variant_tag = f"FDM-Eco v{geom.version} (PLA / PLA+)"
    else:
        open_fill, open_stroke = "#93c5fd", "#2563eb"
        closed_fill, closed_stroke = "#60a5fa", "#1d4ed8"
        variant_tag = f"MJF-Referenz v{geom.version} (PA12)"

    svg = [svg_header(width, height)]
    svg.append(f'  <rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n')

    # Left column: title + structured legend & mechanics summary (x = 24..476)
    svg.append(
        '  <text x="26" y="38" font-family="Arial, Helvetica, sans-serif" font-size="22" '
        'font-weight="700" fill="#0f172a">Detail: Selbstlösender +X-Schnapper</text>\n'
    )
    svg.append(
        f'  <text x="26" y="61" font-family="Arial, Helvetica, sans-serif" font-size="13.5" fill="#475569">'
        f"{variant_tag} · Schnitt durch Rastarm und Durchgangsschlitz</text>\n"
    )

    # Legend box
    svg.append('  <rect x="26" y="80" width="446" height="122" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>\n')
    svg.append(
        f'  <rect x="44" y="98" width="26" height="14" rx="3" fill="{open_fill}" fill-opacity="0.4" '
        f'stroke="{open_stroke}" stroke-width="2" stroke-dasharray="5 3"/>\n'
    )
    svg.append(
        '  <text x="82" y="110" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#1e293b">'
        "Ruhelage / verriegelt im Durchgangsschlitz</text>\n"
    )
    svg.append(
        f'  <rect x="44" y="128" width="26" height="14" rx="3" fill="{closed_fill}" fill-opacity="0.92" '
        f'stroke="{closed_stroke}" stroke-width="2"/>\n'
    )
    svg.append(
        f'  <text x="82" y="140" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#1e293b">'
        f"Max. Einfederung beim Schließen (~{snap_mm:.2f} mm nach innen)</text>\n"
    )
    svg.append('  <rect x="44" y="158" width="26" height="14" rx="3" fill="#cbd5e1" stroke="#475569" stroke-width="1.8"/>\n')
    svg.append(
        '  <text x="82" y="170" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="#1e293b">'
        "Starre +X-Trogwand mit Rabbet-Sitz und Schlitzkante</text>\n"
    )

    # Key dimension / release explanation card
    svg.append('  <rect x="26" y="216" width="446" height="110" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>\n')
    svg.append(
        '  <text x="44" y="242" font-family="Arial, Helvetica, sans-serif" font-size="13.5" font-weight="700" fill="#0f172a">'
        "Werkzeugloses Ein-Finger-Öffnen über Auslöserampe:</text>\n"
    )
    svg.append(
        f'  <text x="44" y="265" font-family="Arial, Helvetica, sans-serif" font-size="12.5" fill="#334155">'
        f"Arm {geom.hook_length:.1f} × {geom.hook_arm:.2f} mm · Rastüberstand {geom.hook_protr:.2f} mm · "
        f"Auslöserampe {geom.hook_release:.1f} mm</text>\n"
    )
    svg.append(
        '  <text x="44" y="287" font-family="Arial, Helvetica, sans-serif" font-size="12.5" fill="#334155">'
        "Beim Anheben an der mittigen Zuglippe gleitet die obere Schräge</text>\n"
    )
    svg.append(
        '  <text x="44" y="306" font-family="Arial, Helvetica, sans-serif" font-size="12.5" fill="#334155">'
        "an der Schlitzoberkante ab und drückt den Arm selbsttätig nach innen.</text>\n"
    )

    # Right viewport card (x = 494..856, y = 80..326, aligned below full-width header)
    svg.append('  <rect x="494" y="80" width="362" height="246" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>\n')

    rabbet_half = cavity_half + geom.shelf_w
    wall_z0 = max(geom.floor, geom.arm_tip_z - 3.0)
    wall_poly = [
        (cavity_half, wall_z0),
        (body_half, wall_z0),
        (body_half, geom.size_z),
        (rabbet_half, geom.size_z),
        (rabbet_half, geom.arm_top_z),
        (cavity_half, geom.arm_top_z),
    ]
    slot_poly = [
        (cavity_half, geom.slot_z_min),
        (body_half, geom.slot_z_min),
        (body_half, geom.slot_z_max),
        (cavity_half, geom.slot_z_max),
    ]
    svg.append(
        f'  <polygon points="{mm_to_svg(wall_poly, origin_x, origin_y, scale)}" '
        'fill="#cbd5e1" stroke="#475569" stroke-width="2"/>\n'
    )
    svg.append(
        f'  <polygon points="{mm_to_svg(slot_poly, origin_x, origin_y, scale)}" '
        'fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>\n'
    )

    slab, _, open_tab = lid_outline(geom, profile)
    lid_stub = [
        (cavity_half - 7.5, geom.arm_top_z),
        (geom.lid_x / 2.0, geom.arm_top_z),
        (geom.lid_x / 2.0, geom.size_z),
        (cavity_half - 7.5, geom.size_z),
    ]
    deflected_tab = [
        (x - snap_mm if z < geom.arm_top_z - 0.05 else x, z)
        for x, z in open_tab
    ]
    svg.append(
        f'  <polygon points="{mm_to_svg(lid_stub, origin_x, origin_y, scale)}" '
        f'fill="{closed_fill}" fill-opacity="0.92" stroke="{closed_stroke}" stroke-width="2"/>\n'
    )
    svg.append(
        f'  <polygon points="{mm_to_svg(open_tab, origin_x, origin_y, scale)}" '
        f'fill="{open_fill}" fill-opacity="0.38" stroke="{open_stroke}" stroke-width="2" stroke-dasharray="6 3"/>\n'
    )
    svg.append(
        f'  <polygon points="{mm_to_svg(deflected_tab, origin_x, origin_y, scale)}" '
        f'fill="{closed_fill}" fill-opacity="0.90" stroke="{closed_stroke}" stroke-width="2"/>\n'
    )

    # Elastic inward deflection arrow centered vertically on the catch nose
    nose_z = (geom.catch_z_min + geom.catch_z_max) / 2.0
    ax0, ay = pt_to_svg(cavity_half - geom.hook_arm - 1.2, nose_z, origin_x, origin_y, scale)
    ax1, _ = pt_to_svg(cavity_half - geom.hook_arm - 5.2, nose_z, origin_x, origin_y, scale)
    svg.append(
        f'  <line x1="{ax0:.1f}" y1="{ay:.1f}" x2="{ax1:.1f}" y2="{ay:.1f}" '
        'stroke="#0f172a" stroke-width="2.2" marker-end="url(#arrow)"/>\n'
    )
    svg.append(
        f'  <text x="{ax1 - 6:.1f}" y="{ay + 4:.1f}" text-anchor="end" '
        f'font-family="Arial, Helvetica, sans-serif" font-size="12" font-weight="700" fill="#0f172a">'
        f"~{snap_mm:.1f} mm</text>\n"
    )

    # Release ramp callout label on right side of wall
    rx, ry = pt_to_svg(body_half + 1.0, (geom.slot_z_max + geom.release_top_z) / 2.0, origin_x, origin_y, scale)
    svg.append(
        f'  <text x="{rx:.1f}" y="{ry:.1f}" font-family="Arial, Helvetica, sans-serif" '
        'font-size="11.5" font-weight="600" fill="#334155">Auslöserampe</text>\n'
    )
    _, sy = pt_to_svg(body_half + 1.0, nose_z, origin_x, origin_y, scale)
    svg.append(
        f'  <text x="{rx:.1f}" y="{sy + 4:.1f}" font-family="Arial, Helvetica, sans-serif" '
        'font-size="11.5" fill="#475569">+X-Schlitz</text>\n'
    )

    svg.append("</svg>\n")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("".join(svg), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate SVG assembly drawings.")
    parser.add_argument("--profile", choices=("mjf", "eco"), default="mjf")
    args = parser.parse_args()

    root = ROOT
    stl_paths = profile_stl_paths(args.profile)
    geom = Geometry.from_profile(args.profile)
    lid_mesh = load_lid_in_assembly_pose(stl_paths["lid"], geom.size_z)
    trough_mesh = trimesh.load_mesh(stl_paths["trough"], force="mesh")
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
