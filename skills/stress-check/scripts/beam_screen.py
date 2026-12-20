#!/usr/bin/env python3
"""Fast hand-calculation stress screen for printed parts (seconds, no mesh).

  beam_screen.py SHAPE --load N [dims] [--layers along|across] [--cycles daily|none]
                 [--filament NAME | --material PLA] [--target 0.5] [--json]

Shapes and dims (mm):
  cantilever  --length L --section rect --b B --h H      point load at the free end
  cantilever  --length L --section round --d D [--di Di]  (tube if --di)
  span        --length L --section rect|round ...         simply supported, centre load
  pin         --d D [--shear-planes 1|2]                  pin or peg in shear
  torsion     --d D [--di Di] --torque Nmm                round shaft (use --load 0)
  tension     --area A2                                    plain tension through a section
  drop        --mass-kg M --height-m H --stiffness K      peak force from drop energy, F = sqrt(2 E K)

--layers: "along" if the bending or tensile stress runs along the layers (part lying flat for a
beam along X/Y), "across" if it pulls layers apart (beam standing along Z). Across uses the
interlayer strength and is usually the one that breaks.
--cycles daily applies the material fatigue ratio (repeated daily load).
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import profile as pf  # noqa: E402
from printlab.materials import props  # noqa: E402


def section(a):
    if a.section == "rect":
        I = a.b * a.h ** 3 / 12.0
        c = a.h / 2.0
        A = a.b * a.h
    else:
        di = a.di or 0.0
        I = math.pi * (a.d ** 4 - di ** 4) / 64.0
        c = a.d / 2.0
        A = math.pi * (a.d ** 2 - di ** 2) / 4.0
    return I, c, A


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shape", choices=["cantilever", "span", "pin", "torsion", "tension", "drop"])
    ap.add_argument("--load", type=float, default=0.0, help="N")
    ap.add_argument("--length", type=float)
    ap.add_argument("--section", choices=["rect", "round"], default="rect")
    ap.add_argument("--b", type=float)
    ap.add_argument("--h", type=float)
    ap.add_argument("--d", type=float)
    ap.add_argument("--di", type=float)
    ap.add_argument("--area", type=float)
    ap.add_argument("--torque", type=float)
    ap.add_argument("--shear-planes", type=int, default=1)
    ap.add_argument("--mass-kg", type=float)
    ap.add_argument("--height-m", type=float)
    ap.add_argument("--stiffness", type=float, help="N/mm")
    ap.add_argument("--layers", choices=["along", "across"], default="along")
    ap.add_argument("--cycles", choices=["none", "daily"], default="none")
    ap.add_argument("--filament")
    ap.add_argument("--material")
    ap.add_argument("--target", type=float)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    prof = pf.load(required=False)
    mat = props(a.material) if a.material else pf.material_props(prof or None, a.filament)
    target = a.target or pf.get(prof, "preferences.lean_target_util", 0.5) or 0.5
    out = dict(shape=a.shape, material=mat["material"], layers=a.layers)

    if a.shape == "drop":
        E = a.mass_kg * 9.81 * a.height_m * 1000.0
        F = math.sqrt(2 * E * a.stiffness)
        out.update(energy_Nmm=round(E, 1), peak_force_N=round(F, 1),
                   note="Feed peak_force_N back in as --load for the member that takes the hit.")
        print(json.dumps(out, indent=None if not a.json else 2))
        return

    sigma = tau = 0.0
    defl = None
    if a.shape in ("cantilever", "span"):
        I, c, A = section(a)
        M = a.load * a.length if a.shape == "cantilever" else a.load * a.length / 4.0
        sigma = M * c / I
        tau = 1.5 * a.load / A if a.section == "rect" else 4 / 3 * a.load / A
        E = mat["E"] if a.layers == "along" else mat["E_T"]
        defl = a.load * a.length ** 3 / ((3 if a.shape == "cantilever" else 48) * E * I)
    elif a.shape == "pin":
        A = math.pi * a.d ** 2 / 4.0 * a.shear_planes
        tau = 4 / 3 * a.load / A
    elif a.shape == "torsion":
        di = a.di or 0.0
        J = math.pi * (a.d ** 4 - di ** 4) / 32.0
        tau = a.torque * (a.d / 2.0) / J
    elif a.shape == "tension":
        sigma = a.load / a.area

    S_norm = mat["S_L"] if a.layers == "along" else mat["S_T"]
    u_norm = sigma / S_norm
    u_shear = tau / mat["S_S"]
    u = max(u_norm, u_shear)
    if a.cycles == "daily":
        u = u / mat["fatigue_ratio"]
        u_norm, u_shear = u_norm / mat["fatigue_ratio"], u_shear / mat["fatigue_ratio"]
    out.update(stress_MPa=round(sigma, 2), shear_MPa=round(tau, 2),
               util_normal=round(u_norm, 3), util_shear=round(u_shear, 3), util=round(u, 3),
               governs="normal" if u_norm >= u_shear else "shear",
               deflection_mm=None if defl is None else round(defl, 3), target=target,
               verdict="OK" if u <= target else ("MARGINAL" if u < 1 else "FAIL"),
               headroom=round(target / u, 2) if u > 0 else None)
    if u < 0.5 * target:
        out["advice"] = "Well under target: remove material and re-check."
    elif u > target:
        out["advice"] = "Over target: enlarge the section (bending scales with depth squared, shear with area), reorient so stress runs along layers, or add a rib or fillet."
    if mat["material"] == "TPU":
        out["advice"] = "TPU: linear screening not meaningful; test print."
    print(json.dumps(out, indent=2 if a.json else None))


if __name__ == "__main__":
    main()
