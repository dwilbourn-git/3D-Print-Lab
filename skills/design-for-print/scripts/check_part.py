#!/usr/bin/env python3
"""Check parts for printability and estimate filament.

  check_part.py FILE [FILE...] [--filament NAME | --material PLA] [--infill 0.15] [--walls 3]
                [--min-wall 1.2] [--brim-ratio 3] [--brim-contact 300] [--json] [--allow-multi]

Hard fails (exit 1): a part with more than one body, or not watertight.
Warnings: does not fit the build volume, thin walls, large overhang area, brim needed.
Uses the user's profile (build volume, nozzle, filament) when one exists.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import meshcheck as mc  # noqa: E402
from printlab import profile as pf  # noqa: E402
from printlab.materials import props  # noqa: E402


def calib(key, default):
    try:
        from printlab.paths import data_dir
        p = data_dir(create=False) / "calibration.json"
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8")).get(key, {}).get("value", default)
    except Exception:
        pass
    return default


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--filament")
    ap.add_argument("--material")
    ap.add_argument("--infill", type=float, default=0.15)
    ap.add_argument("--walls", type=int, default=3)
    ap.add_argument("--min-wall", type=float, default=1.2)
    ap.add_argument("--brim-ratio", type=float, default=3.0)
    ap.add_argument("--brim-contact", type=float, default=None)
    ap.add_argument("--overhang-deg", type=float, default=45.0)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--allow-multi", action="store_true", help="do not fail on multi-body parts")
    a = ap.parse_args()

    prof = pf.load(required=False)
    vol = pf.get(prof, "printer.build_volume_mm")
    nozzle = pf.get(prof, "default_nozzle", 0.4) or 0.4
    mat = props(a.material) if a.material else pf.material_props(prof or None, a.filament)
    line_w = round(nozzle * 1.125, 3)
    brim_contact = a.brim_contact if a.brim_contact is not None else calib("brim.min_contact_mm2", 300.0)

    results, hard = [], False
    for f in a.files:
        for name, m in mc.load_parts(f).items():
            r = dict(file=f, part=name)
            r["bodies"] = mc.bodies(m)
            r["watertight"] = bool(m.is_watertight)
            ext = m.extents
            r["size_mm"] = [round(float(x), 1) for x in ext]
            if vol:
                fits = all(e <= v for e, v in zip(sorted(ext), sorted(vol)))
                r["fits_build_volume"] = bool(fits)
            contact, width = mc.first_layer(m)
            r["bed_contact_mm2"] = round(contact, 1)
            r["base_min_width_mm"] = round(width, 1)
            r["overhang_mm2"] = round(mc.overhang_area(m, a.overhang_deg), 1)
            tf = mc.thin_fraction(m, max(a.min_wall, 2 * line_w))
            r["thin_wall_fraction"] = None if tf is None else round(tf, 3)
            g, parts = mc.mass_estimate(m, mat["density"], line_w=line_w, walls=a.walls, infill=a.infill)
            r["mass_g_est"] = round(g, 1)
            r["volume_cm3"] = round(parts["volume_cm3"], 2)
            r["brim"] = mc.brim_advice(float(ext[2]), contact, width, a.brim_ratio, brim_contact)
            issues = []
            if r["bodies"] != 1:
                issues.append(f"FAIL {r['bodies']} bodies: something is floating or not fused")
                hard = hard or not a.allow_multi
            if not r["watertight"]:
                issues.append("FAIL not watertight")
                hard = True
            if vol and not r["fits_build_volume"]:
                issues.append("WARN larger than build volume: split or rotate")
            if contact == 0:
                issues.append("WARN nothing flat on the bed: reorient so a flat face is down")
            if tf and tf > 0.02:
                issues.append(f"WARN {tf:.0%} of surface thinner than {max(a.min_wall, 2 * line_w):.2f} mm")
            if r["overhang_mm2"] > 0.05 * m.area:
                issues.append(f"WARN {r['overhang_mm2']:.0f} mm2 overhang beyond {a.overhang_deg:g} deg: chamfer, reorient or support")
            r["issues"] = issues
            results.append(r)

    total = round(sum(r["mass_g_est"] for r in results), 1)
    if a.json:
        print(json.dumps(dict(material=mat["material"], infill=a.infill, total_mass_g_est=total, parts=results), indent=2))
    else:
        for r in results:
            print(f"{r['part']}: {r['size_mm']} mm, {r['mass_g_est']} g est, contact {r['bed_contact_mm2']} mm2, "
                  f"bodies {r['bodies']}, watertight {r['watertight']}")
            print(f"  brim: {r['brim']}")
            for i in r["issues"]:
                print("  " + i)
        print(f"Total ~{total} g ({mat['material']}, {a.infill:.0%} infill, {a.walls} walls). Slice for the real figure.")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
