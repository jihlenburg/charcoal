#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Single-source-of-truth loader for constants in carbon_filter_build123d.py.

Parses top-level constant and simple arithmetic assignments from the CAD script
via Python's standard-library AST module without executing build123d exports or
opening the ocp-vscode viewer. Safe to import from FEM solvers, documentation
checks, and Blender's embedded Python interpreter.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CAD_SCRIPT = ROOT / "carbon_filter_build123d.py"
ECO_CAD_SCRIPT = ROOT / "carbon_filter_fdm_eco.py"
PROFILE_SCRIPTS: dict[str, Path] = {
    "mjf": CAD_SCRIPT,
    "eco": ECO_CAD_SCRIPT,
}


def _eval_expr(node: ast.AST, env: dict[str, Any]) -> Any:
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.Tuple):
        return tuple(_eval_expr(elt, env) for elt in node.elts)
    if isinstance(node, ast.UnaryOp):
        val = _eval_expr(node.operand, env)
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            if isinstance(node.op, ast.UAdd):
                return +val
            if isinstance(node.op, ast.USub):
                return -val
    if isinstance(node, ast.BinOp):
        left = _eval_expr(node.left, env)
        right = _eval_expr(node.right, env)
        if (
            isinstance(left, (int, float))
            and not isinstance(left, bool)
            and isinstance(right, (int, float))
            and not isinstance(right, bool)
        ):
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
            if isinstance(node.op, ast.FloorDiv):
                return left // right
            if isinstance(node.op, ast.Pow):
                return left ** right
    raise ValueError("Unsupported AST expression")


def load_cad_params(path: Path = CAD_SCRIPT) -> dict[str, Any]:
    """Return {name: value} for module-level constant assignments."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out: dict[str, Any] = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name):
            continue
        try:
            out[target.id] = _eval_expr(node.value, out)
        except ValueError:
            continue
    return out


def version_slug(version: str) -> str:
    """Convert semantic version '1.1.6' or '1.1.6-eco' to filename slug."""
    return version.replace(".", "_").replace("-", "_")


def load_profile_params(profile: str = "mjf") -> dict[str, Any]:
    if profile not in PROFILE_SCRIPTS:
        raise ValueError(f"Unknown CAD profile {profile!r}; expected one of {tuple(PROFILE_SCRIPTS)}")
    return load_cad_params(PROFILE_SCRIPTS[profile])


def profile_stl_paths(profile: str = "mjf") -> dict[str, Path]:
    """Return canonical STL artifact paths for 'mjf' or 'eco'."""
    p = load_profile_params(profile)
    stl_dir = ROOT / ("output/eco/STL" if profile == "eco" else "output/STL")
    return {
        "trough": stl_dir / str(p["TROUGH_STL_NAME"]),
        "lid": stl_dir / str(p["LID_STL_NAME"]),
    }


CAD_PARAMS: dict[str, Any] = load_cad_params()
VERSION: str = str(CAD_PARAMS["VERSION"])
VERSION_SLUG: str = version_slug(VERSION)


def cad_float(name: str) -> float:
    return float(CAD_PARAMS[name])


def cad_tuple_floats(name: str) -> tuple[float, ...]:
    raw = CAD_PARAMS[name]
    if not isinstance(raw, tuple):
        raise TypeError(f"Expected tuple for {name}, got {type(raw).__name__}")
    return tuple(float(item) for item in raw)
