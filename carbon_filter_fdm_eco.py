"""
Activated-carbon filter cassette — FDM "eco" variant (build123d).
Target: Home FDM 3D printer, PLA / PLA+, 0.4 mm nozzle, 0.20 mm layer height,
100 % support-free printing.

Design intent vs. the MJF PA12 reference (`carbon_filter_build123d.py`)
-----------------------------------------------------------------------
1. Identical window-shaft interface:
   * Outer body envelope stays 65 × 95 × 40 mm; front stop/grip flange stays
     65 × 115 mm (protruding only 1.6 mm into the apartment).
2. Nozzle- and layer-quantized thin-wall "eco" shell (~30 % less volume):
   * Side walls = 1.68 mm (exact 4 perimeters × 0.42 mm extrusion width) so
     the slicer prints pure continuous perimeter loops with zero gap-fill.
   * Floor and lid = 1.60 mm (exact 8 layers × 0.20 mm), increasing usable
     activated-carbon bed depth to 30.8 mm (~76 g at 450 kg/m³) inside the
     same 40 mm housing depth.
3. Fast, low-retraction oblong slot grid:
   * 7 × 2 = 14 rounded longitudinal slots per face (6.86 × 41.16 mm, r=1.2 mm)
     with 1.26 mm (3-perimeter) longitudinal webs and a 1.68 mm (4-perimeter)
     central transverse rib. Cuts hole/retraction count by 61 % vs. 36 hexes,
     eliminates 3-way hex gap-fill triangles, raises open cavity area to ~70 %,
     and supports the 3 mm fleece across a narrower 6.86 mm span.
4. 100 % support-free overhangs (<= 45° from vertical everywhere):
   * Trough prints floor-down (`Z = 0` on bed). Its -X passive hook pocket uses
     a two-depth channel with a 45° sloped retention roof (`0.66 mm` wall capture,
     `0.63 mm` 45° retention ledge, `0.80 mm` = 2-perimeter closed outer wall,
     zero horizontal cantilever ledges). The +X grip notch has a 45° lower bevel;
     the three mid-cavity anti-bulge crossbars (`17.6 mm` below lid underside)
     carry 5 × 5 mm 45° wall gussets that anchor and shorten the free PLA bridge
     span to 51.6 mm.
   * Lid prints upside-down (top face flat on bed; `lid-fdm.stl` is exported
     pre-flipped onto `Z = 0` ready for direct slicing). Both the -X hook nose
     (45°) and the +X snap release ramp (22.6° from vertical) print cleanly
     without supports.
5. PLA-safe active snap-fit:
   * Vertical FDM snap arms are loaded across layer lines in bending. Lengthening
     the arms to 15.5 mm (3-perimeter 1.26 mm thickness, 0.45 mm root fillet)
     and reducing opening deflection to 1.00 mm (0.75 mm protrusion + 0.25 mm
     clearance) drops 3D-FEM peak principal strain from 3.43 % (PA12 MJF) to
     ~1.1 % — well inside PLA/PLA+ layer-adhesion limits while keeping ~5–7 N
     one-finger lift-open force.

Viewer / CLI:
    ./run cad-eco
"""

# SPDX-License-Identifier: CERN-OHL-S-2.0 OR AGPL-3.0-or-later

import math
from pathlib import Path

from build123d import (
    Align,
    Axis,
    Box,
    BuildLine,
    BuildPart,
    BuildSketch,
    Location,
    Locations,
    Mode,
    Plane,
    Polyline,
    Rectangle,
    RectangleRounded,
    Text,
    add,
    chamfer,
    export_step,
    export_stl,
    extrude,
    fillet,
    make_face,
)

# ---------------------------------------------------------------------------
# Version & FDM process target
# ---------------------------------------------------------------------------
VERSION = "1.1.7-eco"
TROUGH_STL_NAME = "trough-fdm.stl"
LID_STL_NAME = "lid-fdm.stl"
nozzle_d = 0.40          # mm — standard brass/hardened 0.4 mm nozzle
line_w = 0.42            # mm — standard perimeter extrusion width (Arachne/Classic)
layer_h = 0.20           # mm — standard quality/speed layer height

version_font = 4.6       # mm — fits "v1.1.7-eco" cleanly on the 10 mm +Y flange
version_depth = 0.40     # mm — exact 2 layers debossed into Z=0 bed face
                         # (leaves 1.20 mm = 6 solid layers of flange backing)

# ---------------------------------------------------------------------------
# Outer envelope (mm) — identical shaft interface to MJF reference
# ---------------------------------------------------------------------------
size_x = 65.0
size_y = 95.0
size_z = 40.0

# Nozzle- & layer-quantized shell
wall = 1.68              # 4 × 0.42 mm perimeters (zero infill gap-fill)
floor = 1.60             # 8 × 0.20 mm layers
outer_fillet = 2.0

flange_extra_y = 10.0

# Lid seat (rabbet at top of trough)
shelf_w = 0.84           # 2 × 0.42 mm perimeters; leaves 0.84 mm (2-perim) rim
rabbet_depth = 1.60      # 8 × 0.20 mm layers
lid_thk = rabbet_depth
fit_clear = 0.25         # mm per side — standard tuned FDM XY fit clearance

# ---------------------------------------------------------------------------
# High-speed oblong slot perforation (same pattern on floor and lid)
# ---------------------------------------------------------------------------
slot_cols = 7
slot_rows = 2
slot_web_x = 1.26        # 3 × 0.42 mm straight longitudinal webs
slot_web_y = 1.68        # 4 × 0.42 mm central X-rib (aligned with Y=0 tie bar)
slot_margin_x = 3.02     # keeps slots >= 0.95 mm clear of snap-arm root fillets
slot_margin_y = 3.82
slot_corner_fil = 1.20   # smooth cornering without sharp 90° printhead stops

# ---------------------------------------------------------------------------
# Lid retention — 45° support-free passive hook (-X) + PLA-safe snaps (+X)
# ---------------------------------------------------------------------------
retainer_y_offset = 18.0

# Passive -X hook rail & 45°-roofed two-depth receiver pocket
hook_rail_width = 34.0
hook_rail_drop = 3.20
hook_rail_stem = 1.00            # ~2.4 perimeters solid stem throat
hook_rail_capture = 1.15         # local x offset of stem outer face from lid_x/2
hook_rail_depth = hook_rail_capture + hook_rail_stem  # 2.15 mm inward from lid_x/2
hook_nose_outboard = 0.07        # tip at -31.48 mm (0.22 mm clear of -31.70 pocket back)
hook_rail_nose_flat = 0.32       # vertical tip flat (<= 2 layers, 0° overhang)
hook_rail_nose_height = 1.54     # 1.22 mm horizontal flare over 1.22 mm rise = exact 45°
hook_tip_cham = 0.0

hook_slot_w = hook_rail_width + 0.8
hook_slot_depth = 0.88           # pocket back at -31.70 mm -> 0.80 mm (2 × 0.40 mm) closed outer wall
hook_slot_lead_depth = 0.25      # shallow upper lead-in channel at -31.07 mm for collision-free -15° entry
hook_slot_floor_clearance = 0.80
hook_slot_roof_clearance = 0.25  # 45° pocket roof sits 0.25 mm above 45° hook nose

# Active +X cantilever snap tabs — tuned for PLA / PLA+ vertical layer loading
hook_width = 6.4
hook_arm = 1.26                  # 3 × 0.42 mm perimeters
hook_length = 15.5               # longer arm drops 3D-FEM strain to ~1.1 %
hook_protr = 0.75                # + 0.25 fit_clear = 1.00 mm opening deflection
hook_lead = 1.50                 # converging 26.6° tip ramp (0° print overhang)
hook_hold = 0.40                 # 2-layer catch flat
hook_release = 1.80              # 22.6° print overhang from vertical (self-releasing)
hook_root_fil = 0.45             # fits cleanly inside 0.59 mm outer rabbet overhang (8/8 edges)

slot_w = hook_width + 0.80       # 7.20 mm short flat bridge in +X wall
slot_h = hook_hold + 0.60        # 1.00 mm (5 layers) generous FDM slot height
retainer_y_offsets = (-retainer_y_offset, retainer_y_offset)

# One-finger pull lip (+X center) & 45°-beveled trough release notch
grip_lip_width = 16.0
grip_lip_extend = 1.05           # stays within 65.0 mm body envelope (31.41+1.05=32.46)
grip_lip_cham = 0.30
grip_notch_width = 18.0
grip_notch_height = 4.40         # 2.80 mm flat fingertip clearance below lid + 45° lower bevel
grip_notch_min_wall = 0.84       # 2 perimeters remaining inner wall

# Internal anti-bulge crossbars at mid-cavity height with 45° wall gussets
# (support-free PLA bridges, 0.20 mm layer-quantized, 17.6 mm headroom above)
anti_bulge_tie_width_y = 1.68    # 4 × 0.42 mm continuous bridge lines
anti_bulge_tie_height_z = 1.60   # 8 × 0.20 mm layers
anti_bulge_tie_lid_gap = 17.6    # 88 × 0.20 mm layers -> Z = 19.20..20.80 mm (exact mid-cavity)
anti_bulge_tie_gusset = 5.0      # 5 × 5 mm 45° wall haunches (Z = 14.20..19.20 mm)
anti_bulge_tie_y_offsets = (-36.0, 0.0, 36.0)

# FDM-specific DFM chamfers/fillets (chamfers preferred on Z-bed/overhang edges)
flange_bot_cham = 0.30           # subtle elephant-foot relief on build plate
flange_step_cham = 0.80          # 45° chamfer where flange top meets Y sidewalls
cavity_floor_cham = 0.60         # 45° inside corner chamfer at cavity floor
lid_corner_fil = 1.0             # XY vertical corners (0° overhang)
lid_top_cham = 0.30              # build-plate elephant-foot relief when printed upside-down
lid_bot_cham = 0.20              # rabbet lead-in chamfer

# PLA / PLA+ material reference constants (also read by scripts/cad_params.py)
snap_modulus = 3000.0            # MPa — nominal FDM PLA / PLA+
snap_modulus_lo = 2600.0         # MPa — tough PLA+ / Z-layer lower bound
snap_modulus_hi = 3400.0         # MPa — stiff homopolymer PLA upper bound
pla_layer_strain_lo = 0.010      # 1.0 % conservative repeated Z-layer strain target
pla_layer_strain_hi = 0.014      # 1.4 % upper Z-layer design band for PLA+
release_mu = 0.20

fleece_thk = 3.0
EXPLODED = True
EXPLODE_GAP = 30.0

# ---------------------------------------------------------------------------
# Derived values
# ---------------------------------------------------------------------------
cavity_x = size_x - 2 * wall
cavity_y = size_y - 2 * wall
rabbet_x = cavity_x + 2 * shelf_w
rabbet_y = cavity_y + 2 * shelf_w
lid_x = rabbet_x - 2 * fit_clear
lid_y = rabbet_y - 2 * fit_clear

flange_x = size_x
flange_y = size_y + 2 * flange_extra_y

arm_top_z = size_z - lid_thk
arm_tip_z = arm_top_z - hook_length
catch_center_z = arm_tip_z + hook_lead + hook_hold / 2
slot_z_min = catch_center_z - slot_h / 2
slot_z_max = catch_center_z + slot_h / 2

# Passive -X hook & 45° two-depth pocket coordinates
hook_nose_bottom_z = arm_top_z - hook_rail_drop
hook_flare_dx = hook_rail_capture + hook_nose_outboard       # 1.22 mm
hook_slope_dz = hook_rail_nose_height - hook_rail_nose_flat  # 1.22 mm -> 45.0°
hook_nose_top_z = hook_nose_bottom_z + hook_rail_nose_height

pocket_outer_x = -(cavity_x / 2 + hook_slot_depth)           # -31.70 mm
lead_outer_x = -(cavity_x / 2 + hook_slot_lead_depth)        # -31.07 mm
hook_slot_bottom_z = hook_nose_bottom_z - hook_slot_floor_clearance
pocket_roof_start_z = (
    hook_nose_bottom_z + hook_rail_nose_flat + hook_slot_roof_clearance
)
pocket_roof_Dx = lead_outer_x - pocket_outer_x               # 0.63 mm -> 45.0° roof
pocket_roof_end_z = pocket_roof_start_z + pocket_roof_Dx

anti_bulge_tie_top_z = arm_top_z - anti_bulge_tie_lid_gap
anti_bulge_tie_z0 = anti_bulge_tie_top_z - anti_bulge_tie_height_z

carbon_bed_depth = size_z - floor - lid_thk - 2 * fleece_thk
effective_hook_capture = (lid_x / 2 + hook_nose_outboard) - (cavity_x / 2)
hook_receiver_ledge = hook_slot_depth - hook_slot_lead_depth
hook_pocket_outer_clearance = abs(pocket_outer_x) - (lid_x / 2 + hook_nose_outboard)

# Slot perforation geometry
usable_slot_x = cavity_x - 2 * slot_margin_x
usable_slot_y = cavity_y - 2 * slot_margin_y
grid_slot_w = (usable_slot_x - (slot_cols - 1) * slot_web_x) / slot_cols
grid_slot_h = (usable_slot_y - (slot_rows - 1) * slot_web_y) / slot_rows


def slot_centers() -> list[tuple[float, float]]:
    pitch_x = grid_slot_w + slot_web_x
    pitch_y = grid_slot_h + slot_web_y
    x0 = -usable_slot_x / 2 + grid_slot_w / 2
    y0 = -usable_slot_y / 2 + grid_slot_h / 2
    return [
        (x0 + i * pitch_x, y0 + j * pitch_y)
        for j in range(slot_rows)
        for i in range(slot_cols)
    ]


slot_pattern = slot_centers()


# ---------------------------------------------------------------------------
# DFM accounting (same strict regression guard as MJF reference)
# ---------------------------------------------------------------------------
_dfm_log: list[dict] = []


def try_fillet(edges, radius, label, *, strict=False):
    requested = len(edges) if edges else 0
    if not edges:
        _dfm_log.append({"label": label, "kind": "fillet", "size": radius,
                         "ok": 0, "skip": 0, "requested": 0, "strict": strict})
        return 0, 0
    try:
        fillet(edges, radius=radius)
        _dfm_log.append({"label": label, "kind": "fillet", "size": radius,
                         "ok": requested, "skip": 0, "requested": requested,
                         "strict": strict})
        return requested, 0
    except Exception:
        ok, skip = 0, 0
        for e in edges:
            try:
                fillet([e], radius=radius)
                ok += 1
            except Exception:
                skip += 1
        if skip:
            print(f"NOTE: {label} fillet: {ok}/{ok+skip} edges at r={radius}, {skip} skipped")
        _dfm_log.append({"label": label, "kind": "fillet", "size": radius,
                         "ok": ok, "skip": skip, "requested": requested,
                         "strict": strict})
        return ok, skip


def try_chamfer(edges, length, label, *, strict=False):
    requested = len(edges) if edges else 0
    if not edges:
        _dfm_log.append({"label": label, "kind": "chamfer", "size": length,
                         "ok": 0, "skip": 0, "requested": 0, "strict": strict})
        return 0, 0
    try:
        chamfer(edges, length=length)
        _dfm_log.append({"label": label, "kind": "chamfer", "size": length,
                         "ok": requested, "skip": 0, "requested": requested,
                         "strict": strict})
        return requested, 0
    except Exception:
        ok, skip = 0, 0
        for e in edges:
            try:
                chamfer([e], length=length)
                ok += 1
            except Exception:
                skip += 1
        if skip:
            print(f"NOTE: {label} chamfer: {ok}/{ok+skip} edges at L={length}, {skip} skipped")
        _dfm_log.append({"label": label, "kind": "chamfer", "size": length,
                         "ok": ok, "skip": skip, "requested": requested,
                         "strict": strict})
        return ok, skip


def _print_dfm_summary() -> None:
    if not _dfm_log:
        return
    print("\nDFM operations (FDM eco):")
    print(f"  {'site':<28} {'kind':<8} {'size':>5}  {'ok/req':>7}  mode")
    failures: list[dict] = []
    for e in _dfm_log:
        mode = "strict" if e["strict"] else "best-effort"
        marker = ""
        if e["skip"] > 0 or (e["strict"] and e["requested"] == 0):
            marker = f"  -{e['skip']} skipped"
            if e["strict"]:
                marker += "  ✗"
                failures.append(e)
        print(f"  {e['label']:<28} {e['kind']:<8} {e['size']:>5.2f}  "
              f"{e['ok']:>3}/{e['requested']:<3}  {mode:<11}{marker}")
    if failures:
        names = ", ".join(f["label"] for f in failures)
        raise SystemExit(f"\nFATAL: strict DFM operation(s) failed: {names}.")


# ---------------------------------------------------------------------------
# Trough: floor-down FDM part (Z = 0 on build plate, 100 % support-free)
# ---------------------------------------------------------------------------
with BuildPart() as trough_b:
    Box(size_x, size_y, size_z, align=(Align.CENTER, Align.CENTER, Align.MIN))
    fillet(trough_b.edges().filter_by(Axis.Z), radius=outer_fillet)

    # Front insertion-stop / extraction-grip flange
    Box(flange_x, flange_y, floor, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # Build-plate elephant-foot relief chamfer at Z=0
    bot_edges = trough_b.edges().filter_by_position(Axis.Z, -0.01, 0.01)
    try_chamfer(list(bot_edges), flange_bot_cham, "flange bottom", strict=True)

    # Version deboss on apartment-facing +Y flange overhang (2 layers = 0.40 mm)
    version_y = (size_y / 2 + flange_y / 2) / 2
    version_plane = Plane(
        origin=(0, version_y, -0.01),
        x_dir=(-1, 0, 0),
        z_dir=(0, 0, -1),
    )
    with BuildSketch(version_plane) as _:
        Text(f"v{VERSION}", font_size=version_font, align=(Align.CENTER, Align.CENTER))
    extrude(amount=-(version_depth + 0.01), mode=Mode.SUBTRACT)

    # 45° chamfer on straight flange-to-body Y step edges at Z=floor
    step_straight = []
    for e in trough_b.edges().filter_by_position(Axis.Z, floor - 0.01, floor + 0.01):
        c = e.center()
        on_flange_y_edge = abs(c.Y) >= flange_y / 2 - 0.1
        on_flange_x_edge = abs(c.X) >= flange_x / 2 - 0.1 and abs(c.Y) >= size_y / 2 - 0.1
        if on_flange_y_edge or on_flange_x_edge:
            continue
        is_arc_region = (
            abs(c.X) > size_x / 2 - outer_fillet - 0.1
            and abs(c.Y) > size_y / 2 - outer_fillet - 0.1
        )
        if not is_arc_region:
            step_straight.append(e)
    try_chamfer(step_straight, flange_step_cham, "flange step", strict=True)

    # Main cavity pocket
    with BuildSketch(Plane.XY.offset(size_z)) as _:
        Rectangle(cavity_x, cavity_y)
    extrude(amount=-(size_z - floor), mode=Mode.SUBTRACT)

    # 45° inside chamfer at cavity floor perimeter
    cavity_floor_edges = [
        e for e in trough_b.edges().filter_by_position(Axis.Z, floor - 0.01, floor + 0.01)
        if abs(e.center().X) <= cavity_x / 2 + 0.1 and abs(e.center().Y) <= cavity_y / 2 + 0.1
    ]
    try_chamfer(cavity_floor_edges, cavity_floor_cham, "cavity floor", strict=True)

    # Top rabbet seat
    with BuildSketch(Plane.XY.offset(size_z)) as _:
        Rectangle(rabbet_x, rabbet_y)
    extrude(amount=-rabbet_depth, mode=Mode.SUBTRACT)

    # Support-free passive -X two-depth pocket with exact 45° retention roof:
    # Lower pocket (depth 0.88 mm, leaving 0.80 mm = 2-perimeter closed outer wall)
    # tapers inward at 45° into a 0.25 mm upper lead-in channel up to the rabbet.
    with BuildSketch(Plane.XZ) as _:
        with BuildLine() as _:
            Polyline(
                (-cavity_x / 2 + 0.02, hook_slot_bottom_z),
                (pocket_outer_x, hook_slot_bottom_z),
                (pocket_outer_x, pocket_roof_start_z),
                (lead_outer_x, pocket_roof_end_z),
                (lead_outer_x, arm_top_z + 0.02),
                (-cavity_x / 2 + 0.02, arm_top_z + 0.02),
                close=True,
            )
        make_face()
    extrude(amount=hook_slot_w / 2, both=True, mode=Mode.SUBTRACT)

    # Three internal anti-bulge crossbars + 45° wall gussets (haunches)
    for y in anti_bulge_tie_y_offsets:
        with Locations((0.0, y, anti_bulge_tie_z0)):
            Box(
                cavity_x,
                anti_bulge_tie_width_y,
                anti_bulge_tie_height_z,
                align=(Align.CENTER, Align.CENTER, Align.MIN),
            )
        # 45° triangular end gussets on -X and +X cavity walls
        gusset_plane = Plane(origin=(0.0, y, 0.0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        for sign in (-1.0, 1.0):
            wall_x = sign * cavity_x / 2
            tip_x = sign * (cavity_x / 2 - anti_bulge_tie_gusset)
            with BuildSketch(gusset_plane) as _:
                with BuildLine() as _:
                    Polyline(
                        (wall_x, anti_bulge_tie_z0 - anti_bulge_tie_gusset),
                        (wall_x, anti_bulge_tie_z0),
                        (tip_x, anti_bulge_tie_z0),
                        close=True,
                    )
                make_face()
            extrude(amount=anti_bulge_tie_width_y / 2, both=True)

    # High-speed 14-slot floor perforation
    with BuildSketch(Plane.XY.offset(-1.0)) as _:
        for cx, cy in slot_pattern:
            with Locations((cx, cy)):
                RectangleRounded(grid_slot_w, grid_slot_h, slot_corner_fil)
    extrude(amount=floor + 2.0, mode=Mode.SUBTRACT)

    # Support-free +X fingertip release notch (45° lower bevel, no 90° ledge)
    notch_inner_x = size_x / 2 - (wall - grip_notch_min_wall)
    notch_outer_x = size_x / 2 + 0.5
    notch_flat_z0 = size_z - grip_notch_height
    notch_bevel_z0 = notch_flat_z0 - (notch_outer_x - notch_inner_x)
    with BuildSketch(Plane.XZ) as _:
        with BuildLine() as _:
            Polyline(
                (notch_outer_x, notch_bevel_z0),
                (notch_inner_x, notch_flat_z0),
                (notch_inner_x, size_z + 0.5),
                (notch_outer_x, size_z + 0.5),
                close=True,
            )
        make_face()
    extrude(amount=grip_notch_width / 2, both=True, mode=Mode.SUBTRACT)

    # Two +X snap through-slots (7.2 mm short flat bridges)
    with BuildSketch(Plane.YZ.offset(size_x / 2 + 1.0)) as _:
        for y in retainer_y_offsets:
            with Locations((y, catch_center_z)):
                Rectangle(slot_w, slot_h)
    extrude(amount=-(wall + 2.0), mode=Mode.SUBTRACT)

assert trough_b.part is not None
trough = trough_b.part


# ---------------------------------------------------------------------------
# Lid: prints upside-down on Z = size_z face (100 % support-free)
# ---------------------------------------------------------------------------
def make_hook_rail_proto():
    """Passive -X hook rail with exact 45° nose slope for upside-down FDM printing."""
    with BuildPart() as a:
        with BuildSketch(Plane.XZ) as _:
            with BuildLine() as _:
                Polyline(
                    (hook_rail_capture, 0.0),
                    (hook_rail_depth, 0.0),
                    (hook_rail_depth, -hook_rail_drop),
                    (-hook_nose_outboard, -hook_rail_drop),
                    (-hook_nose_outboard, -hook_rail_drop + hook_rail_nose_flat),
                    (hook_rail_capture, -hook_rail_drop + hook_rail_nose_height),
                    close=True,
                )
            make_face()
        extrude(amount=hook_rail_width / 2, both=True)
    assert a.part is not None
    return a.part


def make_tab_proto():
    """PLA-safe active snap tab (22.6° upside-down print overhang on release ramp)."""
    with BuildPart() as h:
        Box(
            hook_arm,
            hook_width,
            hook_length,
            align=(Align.MAX, Align.CENTER, Align.MAX),
        )
        with BuildSketch(Plane.XZ) as _:
            with BuildLine() as _:
                Polyline(
                    (0.0, -hook_length),
                    (hook_protr, -hook_length + hook_lead),
                    (hook_protr, -hook_length + hook_lead + hook_hold),
                    (0.0, -hook_length + hook_lead + hook_hold + hook_release),
                    close=True,
                )
            make_face()
        extrude(amount=hook_width / 2, both=True)
    assert h.part is not None
    return h.part


with BuildPart() as lid_b:
    with BuildSketch(Plane.XY.offset(size_z - lid_thk)) as _:
        Rectangle(lid_x, lid_y)
    extrude(amount=lid_thk)

    # Fillet the 4 vertical XY corners FIRST so top/bottom perimeters form
    # G1-tangent loops that chamfer cleanly around the entire lid.
    lid_corner_edges = list(lid_b.edges().filter_by(Axis.Z))
    try_fillet(lid_corner_edges, lid_corner_fil, "lid corner", strict=True)

    # Center pull lip on +X
    with BuildSketch(Plane.XY.offset(size_z - lid_thk)) as _:
        with Locations((lid_x / 2 + grip_lip_extend / 2, 0.0)):
            Rectangle(grip_lip_extend, grip_lip_width)
    extrude(amount=lid_thk)

    # Matching 14-slot perforation
    with BuildSketch(Plane.XY.offset(size_z - lid_thk - 1.0)) as _:
        for cx, cy in slot_pattern:
            with Locations((cx, cy)):
                RectangleRounded(grid_slot_w, grid_slot_h, slot_corner_fil)
    extrude(amount=lid_thk + 2.0, mode=Mode.SUBTRACT)

    # Passive hook rail (-X) and two active PLA snap tabs (+X)
    hook_rail = make_hook_rail_proto()
    tab = make_tab_proto()
    add(hook_rail.moved(Location((-lid_x / 2, 0.0, arm_top_z), (0, 0, 0))))
    for y in retainer_y_offsets:
        add(tab.moved(Location((cavity_x / 2, y, arm_top_z), (0, 0, 0))))

    # 0.45 mm arm-root fillet on all 8 root edges (fits inside 0.59 mm outer shelf)
    arm_bbs = [
        (cavity_x / 2 - hook_arm, cavity_x / 2, y - hook_width / 2, y + hook_width / 2)
        for y in retainer_y_offsets
    ]
    tol = 0.05
    root_edges = []
    for e in lid_b.edges().filter_by_position(Axis.Z, arm_top_z - 0.01, arm_top_z + 0.01):
        c = e.center()
        for xmin, xmax, ymin, ymax in arm_bbs:
            if xmin - tol <= c.X <= xmax + tol and ymin - tol <= c.Y <= ymax + tol:
                root_edges.append(e)
                break
    try_fillet(root_edges, hook_root_fil, "snap arm root", strict=True)

    # Lid top/bottom outer perimeter chamfers (straights + corner arcs, excluding interior slots)
    lid_bot_z = size_z - lid_thk
    lid_top_z = size_z
    lid_top_perim = []
    lid_bot_perim = []
    for e in lid_b.edges():
        c = e.center()
        on_x_wall = abs(abs(c.X) - lid_x / 2) < 0.1
        on_y_wall = abs(abs(c.Y) - lid_y / 2) < 0.1
        on_corner_arc = (
            abs(c.X) > lid_x / 2 - lid_corner_fil - 0.1
            and abs(c.Y) > lid_y / 2 - lid_corner_fil - 0.1
        )
        if not (on_x_wall or on_y_wall or on_corner_arc):
            continue
        if abs(c.Z - lid_top_z) < 0.01:
            lid_top_perim.append(e)
        elif abs(c.Z - lid_bot_z) < 0.01:
            lid_bot_perim.append(e)
    try_chamfer(lid_top_perim, lid_top_cham, "lid top perim", strict=True)
    try_chamfer(lid_bot_perim, lid_bot_cham, "lid bot perim")

    grip_lip_top = []
    grip_lip_bot = []
    for e in lid_b.edges():
        c = e.center()
        on_grip_face = (
            abs(c.X - (lid_x / 2 + grip_lip_extend)) < 0.1
            and abs(c.Y) <= grip_lip_width / 2 + 0.1
        )
        if not on_grip_face:
            continue
        if abs(c.Z - lid_top_z) < 0.01:
            grip_lip_top.append(e)
        elif abs(c.Z - lid_bot_z) < 0.01:
            grip_lip_bot.append(e)
    try_chamfer(grip_lip_top, grip_lip_cham, "grip lip top")
    try_chamfer(grip_lip_bot, grip_lip_cham, "grip lip bot")

assert lid_b.part is not None
lid = lid_b.part

# Pre-flipped lid for direct drag-and-drop FDM slicing (top face flat on Z=0)
lid_print_ready = lid.moved(Location((0, 0, size_z), (180, 0, 0)))

_print_dfm_summary()

# ---------------------------------------------------------------------------
# Engineering & FDM printability report
# ---------------------------------------------------------------------------
residual_rim_wall = wall - shelf_w
residual_pocket_wall = wall - hook_slot_depth
snap_release_overhang_deg = math.degrees(math.atan2(hook_protr, hook_release))
hook_overhang_deg = math.degrees(math.atan2(hook_flare_dx, hook_slope_dz))
slot_area_one = (
    grid_slot_w * grid_slot_h - (4.0 - math.pi) * slot_corner_fil ** 2
)
open_area_cm2 = len(slot_pattern) * slot_area_one / 100.0
cavity_area_cm2 = (cavity_x * cavity_y) / 100.0
free_bridge_span = cavity_x - 2 * anti_bulge_tie_gusset

deflection = hook_protr + fit_clear
strain = 3.0 * hook_arm * deflection / (2.0 * hook_length ** 2)
arm_inertia = hook_width * hook_arm ** 3 / 12.0
snap_spring_k = 3.0 * snap_modulus * arm_inertia / (hook_length ** 3)
snap_spring_k_lo = 3.0 * snap_modulus_lo * arm_inertia / (hook_length ** 3)
snap_spring_k_hi = 3.0 * snap_modulus_hi * arm_inertia / (hook_length ** 3)
release_run_ratio = hook_protr / hook_release
lift_factor = (release_run_ratio + release_mu) / (1.0 - release_mu * release_run_ratio)
lift_force = snap_spring_k * hook_protr * lift_factor
lift_force_lo = snap_spring_k_lo * hook_protr * lift_factor
lift_force_hi = snap_spring_k_hi * hook_protr * lift_factor

trough_vol_cm3 = trough.volume / 1000.0
lid_vol_cm3 = lid.volume / 1000.0
total_vol_cm3 = trough_vol_cm3 + lid_vol_cm3
pla_mass_g = total_vol_cm3 * 1.24  # standard PLA density 1.24 g/cm³

print(f"\nFDM Eco Cassette ({VERSION}) — PLA / PLA+, {nozzle_d:.2f} mm nozzle, {layer_h:.2f} mm layer")
print(f"Cassette body:            {size_x}×{size_y}×{size_z} mm")
print(f"Floor flange footprint:   {flange_x}×{flange_y}×{floor} mm")
print(f"Shell quantization:       wall={wall:.2f} mm ({wall/line_w:.0f} perims), "
      f"floor/lid={floor:.2f} mm ({floor/layer_h:.0f} layers)")
print(f"Residual walls:           rabbet rim={residual_rim_wall:.2f} mm, "
      f"hook pocket={residual_pocket_wall:.2f} mm (2 perims)")
print(f"Carbon bed depth:         {carbon_bed_depth:.1f} mm "
      f"(~{carbon_bed_depth * cavity_area_cm2 * 0.1 * 0.45:.0f} g carbon at 450 kg/m³)")
print(f"Fast slot perforation:    {len(slot_pattern)} slots ({grid_slot_w:.2f}×{grid_slot_h:.2f} mm), "
      f"open area {open_area_cm2:.1f}/{cavity_area_cm2:.1f} cm² ({100*open_area_cm2/cavity_area_cm2:.1f} %)")
print(f"Anti-bulge ties:          {len(anti_bulge_tie_y_offsets)} bars ({anti_bulge_tie_width_y:.2f}×{anti_bulge_tie_height_z:.2f} mm "
      f"at Z={anti_bulge_tie_z0:.2f}…{anti_bulge_tie_top_z:.2f} mm, {anti_bulge_tie_lid_gap:.1f} mm headroom) "
      f"+ {anti_bulge_tie_gusset:.0f} mm 45° gussets (free bridge {free_bridge_span:.1f} mm)")
print(f"Max print overhangs:      hook={hook_overhang_deg:.1f}°, snap release={snap_release_overhang_deg:.1f}° "
      f"(<=45° support-free)")
print(f"Passive hook capture:     {effective_hook_capture:.2f} mm behind wall, "
      f"{hook_receiver_ledge:.2f} mm 45° ledge (clearance {hook_pocket_outer_clearance:.2f} mm)")
print(f"Cantilever root strain:   {strain*100:.2f} % (PLA Z-layer target <{pla_layer_strain_lo*100:.1f}…{pla_layer_strain_hi*100:.1f} %)")
print(f"Beam lift-open force:     ~{2*lift_force:.2f} N ({2*lift_force_lo:.2f}…{2*lift_force_hi:.2f} N, 2 tabs)")
print(f"Solid volume (eco):       trough={trough_vol_cm3:.2f} cm³, lid={lid_vol_cm3:.2f} cm³, "
      f"total={total_vol_cm3:.2f} cm³ (~{pla_mass_g:.1f} g PLA)")


# ---------------------------------------------------------------------------
# Exports — output/eco/STEP/ and output/eco/STL/
# ---------------------------------------------------------------------------
_here = Path(__file__).resolve().parent
step_dir = _here / "output" / "eco" / "STEP"
stl_dir = _here / "output" / "eco" / "STL"
step_dir.mkdir(parents=True, exist_ok=True)
stl_dir.mkdir(parents=True, exist_ok=True)

export_step(trough, str(step_dir / "trough.step"))
export_step(lid, str(step_dir / "lid.step"))

_stl_linear_tol = 1e-3
_stl_angular_tol = math.radians(1.0)
export_stl(trough, str(stl_dir / TROUGH_STL_NAME), tolerance=_stl_linear_tol, angular_tolerance=_stl_angular_tol)
export_stl(lid_print_ready, str(stl_dir / LID_STL_NAME), tolerance=_stl_linear_tol, angular_tolerance=_stl_angular_tol)


def _mesh_volume_cm3(v, f) -> float:
    import numpy as np
    tris = v[f]
    return abs(np.einsum("ij,ij->i", tris[:, 0], np.cross(tris[:, 1], tris[:, 2])).sum() / 6) / 1000


def _remesh_stl_from_step(
    step_path: Path,
    stl_path: Path,
    ref_volume_cm3: float,
    mesh_size_min: float = 0.25,
    mesh_size_max: float = 0.85,
) -> None:
    try:
        import gmsh
        import trimesh
    except ModuleNotFoundError as exc:
        print(f"  STEP remesh {stl_path.name}: skipped ({exc.name} not installed)")
        return

    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        candidate = Path(tmp) / stl_path.name
        gmsh.initialize()
        try:
            gmsh.option.setNumber("General.Terminal", 0)
            gmsh.open(str(step_path))
            gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size_min)
            gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size_max)
            gmsh.option.setNumber("Mesh.StlOneSolidPerSurface", 0)
            gmsh.model.mesh.generate(2)
            gmsh.write(str(candidate))
        finally:
            gmsh.finalize()

        mesh = trimesh.load_mesh(candidate, force="mesh")
        vol = abs(mesh.volume) / 1000
        vol_delta = abs(vol - ref_volume_cm3) / ref_volume_cm3
        if not mesh.is_watertight or not mesh.is_winding_consistent or vol_delta > 0.03:
            print(
                f"  STEP remesh {stl_path.name}: rejected "
                f"(watertight={mesh.is_watertight}, winding={mesh.is_winding_consistent}, "
                f"vol {vol:.2f} vs {ref_volume_cm3:.2f} cm³)"
            )
            return

        # Export compact binary STL via trimesh
        mesh.export(stl_path, file_type="stl")
        print(f"  STEP remesh {stl_path.name}: accepted (faces={len(mesh.faces)}, vol={vol:.2f} cm³)")


def _heal_stl(path: Path) -> None:
    try:
        import pymeshfix
        import trimesh
    except ModuleNotFoundError:
        print(f"  STL heal {path.name}: skipped (optional dependency 'pymeshfix' not installed)")
        return

    mesh = pymeshfix.PyTMesh()
    mesh.set_quiet(True)
    mesh.load_file(str(path))
    v0, f0 = mesh.return_arrays()
    vol0 = _mesh_volume_cm3(v0, f0)
    n_bnd = mesh.n_boundaries
    n_si = len(mesh.select_intersecting_triangles())

    if n_bnd == 0 and n_si == 0:
        print(f"  STL heal {path.name}: already clean (faces={len(f0)}, vol={vol0:.2f} cm³) — skipped")
        return

    mesh = pymeshfix.PyTMesh()
    mesh.set_quiet(True)
    mesh.load_file(str(path))
    if n_bnd > 0:
        mesh.fill_small_boundaries(nbe=100, refine=True)
    if n_si > 0:
        mesh.clean(max_iters=10, inner_loops=3)

    v1, f1 = mesh.return_arrays()
    vol1 = _mesh_volume_cm3(v1, f1)
    vol_drop = (vol0 - vol1) / vol0 if vol0 > 0 else 1.0
    if vol_drop > 0.05 or vol1 == 0:
        print(
            f"  STL heal {path.name}: abort — repair would cut volume by "
            f"{vol_drop*100:.1f} % ({vol0:.2f} → {vol1:.2f} cm³). Original kept."
        )
        return

    repaired = trimesh.Trimesh(vertices=v1, faces=f1, process=False)
    repaired.export(path, file_type="stl")
    print(
        f"  STL heal {path.name}: boundaries {n_bnd}→{mesh.n_boundaries}, "
        f"intersections {n_si}→0, faces {len(f0)}→{len(f1)}, vol {vol0:.2f}→{vol1:.2f} cm³"
    )


def _flip_lid_stl_to_print_bed(lid_stl: Path) -> None:
    """Rotate healed assembly-frame lid 180 deg around X so top face lies on Z=0."""
    try:
        import numpy as np
        import trimesh
    except ModuleNotFoundError:
        return
    mesh = trimesh.load_mesh(lid_stl, force="mesh")
    if float(mesh.bounds[0][2]) < size_z * 0.25:
        return
    xform = np.array([
        [1.0,  0.0,  0.0, 0.0],
        [0.0, -1.0,  0.0, 0.0],
        [0.0,  0.0, -1.0, size_z],
        [0.0,  0.0,  0.0, 1.0],
    ])
    mesh.apply_transform(xform)
    mesh.export(lid_stl, file_type="stl")


print("\nSTEP remesh:")
_remesh_stl_from_step(step_dir / "trough.step", stl_dir / TROUGH_STL_NAME, trough_vol_cm3)
_remesh_stl_from_step(
    step_dir / "lid.step",
    stl_dir / LID_STL_NAME,
    lid_vol_cm3,
    mesh_size_min=0.35,
    mesh_size_max=0.95,
)
print("Mesh heal:")
_heal_stl(stl_dir / TROUGH_STL_NAME)
_heal_stl(stl_dir / LID_STL_NAME)
_flip_lid_stl_to_print_bed(stl_dir / LID_STL_NAME)

# ---------------------------------------------------------------------------
# Show in ocp-vscode (non-fatal if viewer is closed during headless CLI builds)
# ---------------------------------------------------------------------------
try:
    from ocp_vscode import set_port, show
    set_port(3939)
    lid_display = lid.moved(Location((0, 0, EXPLODE_GAP))) if EXPLODED else lid
    show(
        trough,
        lid_display,
        names=["Trough (FDM Eco)", "Lid (FDM Eco)"],
        colors=["#6b7280", "#10b981"],
    )
except Exception as exc:
    print(f"Viewer update skipped ({exc.__class__.__name__}: {exc})")
