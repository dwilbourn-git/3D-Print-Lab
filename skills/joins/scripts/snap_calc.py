#!/usr/bin/env python3
"""Cantilever snap-fit check (rectangular arm, uniform or tapered).

  snap_calc.py --t 1.4 --deflection 1.0 [--length 15] [--width 6] [--taper 1.0]
               [--layers along|across] [--uses many|once] [--filament NAME | --material PLA]

Root strain eps = 1.5 * t * y / L^2 (uniform arm; a taper to half thickness at the tip
multiplies the allowed deflection by about 1.6). Without --length, prints the minimum length.
Allowable strain from the material (PLA 1.2%), halved if the arm bends across layers,
and up to 2x for a one-time assembly.
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import profile as pf  # noqa: E402
from printlab.materials import props  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--t", type=float, required=True, help="root thickness mm (in bending direction)")
    ap.add_argument("--deflection", type=float, required=True, help="hook depth / deflection mm")
    ap.add_argument("--length", type=float)
    ap.add_argument("--width", type=float, default=5.0)
    ap.add_argument("--taper", type=float, default=1.0, help="tip/root thickness ratio (0.5 = halves)")
    ap.add_argument("--layers", choices=["along", "across"], default="along")
    ap.add_argument("--uses", choices=["many", "once"], default="many")
    ap.add_argument("--filament")
    ap.add_argument("--material")
    a = ap.parse_args()

    prof = pf.load(required=False)
    mat = props(a.material) if a.material else pf.material_props(prof or None, a.filament)
    allow = mat["snap_strain"] * (0.5 if a.layers == "across" else 1.0) * (2.0 if a.uses == "once" else 1.0)
    # taper factor: K = 1 uniform, about 1.64 at taper 0.5 (linear interpolation is close enough)
    K = 1.0 + (1.0 - a.taper) * 1.28
    out = dict(material=mat["material"], allowable_strain=round(allow, 4), taper_factor=round(K, 2))
    lmin = math.sqrt(1.5 * a.t * a.deflection / (allow * K))
    out["min_length_mm"] = round(lmin, 1)
    if a.length:
        eps = 1.5 * a.t * a.deflection / (a.length ** 2 * K)
        E = mat["E"] if a.layers == "along" else mat["E_T"]
        force = a.width * a.t ** 2 * E * eps / (6 * a.length)
        out.update(length_mm=a.length, root_strain=round(eps, 4), util=round(eps / allow, 2),
                   deflection_force_N=round(force, 1),
                   verdict="OK" if eps <= allow else "TOO STIFF: lengthen, thin or taper the arm")
        if eps < 0.5 * allow:
            out["lean"] = "Strain well under allowable: arm can be shorter or thinner."
    notes = []
    if a.width < 5:
        notes.append("Arms under 5 mm wide are fragile.")
    if a.layers == "across":
        notes.append("Arm bends across layers: re-orient so it lies flat if at all possible.")
    if mat["material"] == "PLA":
        notes.append("PLA: prefer short-travel beads or pins with beads; brittle PLAs need extra margin.")
    notes.append("Root fillet at least 0.5 x t; lead-in about 30 deg; return 45 deg (releasable) or 90 deg (permanent).")
    out["notes"] = notes
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
