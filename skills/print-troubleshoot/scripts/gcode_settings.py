#!/usr/bin/env python3
"""Read the slicer settings embedded in a G-code file and flag risky ones.

  gcode_settings.py show FILE [KEY ...]      all settings, or just these keys
  gcode_settings.py diff GOOD BAD [--all]    settings that differ (default: the ones that matter)
  gcode_settings.py check FILE [--filament NAME]

Works with slicers that write "; key = value" config blocks (Orca, Bambu Studio, Creality Print,
PrusaSlicer, SuperSlicer). Cura writes little; expect sparse results.
Compare a failed print against one that worked: the difference is usually the answer.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import profile as pf  # noqa: E402

LINE = re.compile(r"^;\s*([A-Za-z0-9_ \-\[\]]+?)\s*=\s*(.*)$")
KEY_SETTINGS = [
    "print_settings_id", "filament_settings_id", "printer_settings_id", "nozzle_diameter", "layer_height",
    "initial_layer_print_height", "line_width", "initial_layer_line_width", "outer_wall_line_width",
    "inner_wall_line_width", "wall_loops", "top_shell_layers", "bottom_shell_layers", "sparse_infill_density",
    "sparse_infill_pattern", "brim_type", "brim_width", "skirt_loops", "enable_support", "support_type",
    "support_critical_regions_only", "elefant_foot_compensation", "elephant_foot_compensation",
    "nozzle_temperature", "nozzle_temperature_initial_layer", "bed_temperature", "hot_plate_temp",
    "textured_plate_temp", "filament_flow_ratio", "filament_max_volumetric_speed", "outer_wall_speed",
    "inner_wall_speed", "sparse_infill_speed", "initial_layer_speed", "default_acceleration",
    "outer_wall_acceleration", "chamber_temperature", "curr_bed_type", "wall_generator",
    # PrusaSlicer names
    "perimeters", "fill_density", "brim_width", "first_layer_extrusion_width", "extrusion_multiplier",
    "temperature", "first_layer_temperature", "support_material",
]


def read(path):
    out = {}
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.startswith(";"):
                continue
            m = LINE.match(line.strip())
            if m:
                out[m.group(1).strip()] = m.group(2).strip()
    return out


def pick(*vals):
    for v in vals:
        if v is not None:
            return v
    return None


def first(v):
    if v is None:
        return None
    try:
        return float(str(v).split(",")[0].strip().rstrip("%"))
    except ValueError:
        return None


def check(s, fil=None):
    flags = []
    noz = pick(first(s.get("nozzle_diameter")), 0.4)
    if s.get("brim_type") in ("no_brim",) or (s.get("brim_type") == "auto_brim" and first(s.get("brim_width")) == 0):
        flags.append("Brim off or auto with width 0: tall or narrow parts may get no brim. Use outer brim 5 to 8 mm for them.")
    ilw = pick(first(s.get("initial_layer_line_width")), first(s.get("first_layer_extrusion_width")))
    if ilw is not None and ilw == 0:
        flags.append("First-layer line width is auto (0): thin first layers lost adhesion in the author's tests; set about 1.1 x nozzle.")
    elif ilw and ilw < noz * 1.05:
        flags.append(f"First-layer line width {ilw} is under 1.05 x nozzle {noz}: widen for adhesion.")
    lw = first(s.get("line_width"))
    if lw is not None and lw == 0:
        flags.append("Line width auto (0): process may not match this nozzle.")
    for k in ("outer_wall_line_width", "inner_wall_line_width"):
        v = first(s.get(k))
        if v and (v < noz * 0.9 or v > noz * 1.6):
            flags.append(f"{k} {v} does not suit nozzle {noz}: process built for another nozzle?")
    efc = s.get("elefant_foot_compensation", s.get("elephant_foot_compensation"))
    if efc is not None and first(efc) == 0:
        flags.append("No elephant-foot compensation: joints near the bed come out tight.")
    if s.get("support_critical_regions_only") == "1":
        flags.append("Support 'critical regions only' is on: islands starting mid-air go unsupported.")
    flow = pick(first(s.get("filament_flow_ratio")), first(s.get("extrusion_multiplier")))
    if flow and flow >= 1.0:
        flags.append(f"Flow ratio {flow}: maker PLA profiles typically use about 0.95; check for over-extrusion.")
    t = pick(first(s.get("nozzle_temperature")), first(s.get("temperature")))
    if fil and t and fil.get("nozzle_c"):
        lo, hi = fil["nozzle_c"]
        if not lo <= t <= hi:
            flags.append(f"Nozzle {t} C outside {fil['name']} range {lo}-{hi} C.")
    return flags


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("show")
    p.add_argument("file")
    p.add_argument("keys", nargs="*")
    p = sub.add_parser("diff")
    p.add_argument("good")
    p.add_argument("bad")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("check")
    p.add_argument("file")
    p.add_argument("--filament")
    a = ap.parse_args()

    if a.cmd == "show":
        s = read(a.file)
        keys = a.keys or [k for k in KEY_SETTINGS if k in s]
        print(json.dumps({k: s.get(k) for k in keys}, indent=2))
    elif a.cmd == "diff":
        g, b = read(a.good), read(a.bad)
        keys = sorted(set(g) | set(b)) if a.all else [k for k in KEY_SETTINGS if k in g or k in b]
        rows = {k: {"good": g.get(k), "bad": b.get(k)} for k in keys if g.get(k) != b.get(k)}
        print(json.dumps(rows, indent=2))
    else:
        s = read(a.file)
        if not s:
            sys.exit("No '; key = value' settings found in this G-code.")
        prof = pf.load(required=False)
        fil = pf.filament(prof, a.filament or s.get("filament_settings_id", "").strip('"')) if prof else None
        print(json.dumps(dict(process=s.get("print_settings_id"), filament=s.get("filament_settings_id"),
                              flags=check(s, fil) or ["No known risky settings found."]), indent=2))


if __name__ == "__main__":
    main()
