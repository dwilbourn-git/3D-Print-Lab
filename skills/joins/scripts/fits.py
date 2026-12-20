#!/usr/bin/env python3
"""Hole and pin sizes for a chosen FDM fit.

  fits.py FIT --nominal D [--feature pin|hole]
  fits.py table

FIT: press, push, click, slide, rotate, loose, print-in-place.
Clearances are radial (per side). The user's calibration (log.py calib fit.<fit>_radial_mm X)
overrides the defaults. Apply clearances after any scaling; never scale a clearance.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab.paths import data_dir  # noqa: E402

DEFAULTS = {  # radial mm, note
    "press": (0.0, "Model at size, add crush ribs (bore +0.4, ribs reach 0.2 in) and chamfers."),
    "push": (0.15, "Hand push fit, removable."),
    "click": (0.10, "Add a 0.3 to 0.5 mm bead on the pin and a groove 0.1 larger in the socket; slot the pin."),
    "slide": (0.20, "Slides with no wobble; add a detent bump for drawers and lids."),
    "rotate": (0.30, "Turns freely: hinges, axles. Journal of 0.9 mm diametral worked for a printed axle."),
    "loose": (0.45, "Drops in, rattles."),
    "print-in-place": (0.30, "Gap between moving parts printed together; 0.2 fuses, 0.5 wobbles."),
}


def calib():
    try:
        p = data_dir(create=False) / "calibration.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    except Exception:
        return {}


def clearance(fit):
    c = calib().get(f"fit.{fit.replace('-', '_')}_radial_mm")
    if c:
        return float(c["value"]), "your calibration"
    return DEFAULTS[fit][0], "plugin default (calibrate with a tolerance test)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fit", choices=list(DEFAULTS) + ["table"])
    ap.add_argument("--nominal", type=float)
    ap.add_argument("--feature", choices=["pin", "hole"], default="hole",
                    help="which part you are sizing (the other stays at nominal)")
    a = ap.parse_args()
    if a.fit == "table":
        for k in DEFAULTS:
            c, src = clearance(k)
            print(f"{k:15s} {c:.2f} mm per side ({src}) - {DEFAULTS[k][1]}")
        return
    if a.nominal is None:
        sys.exit("--nominal required")
    c, src = clearance(a.fit)
    size = a.nominal + 2 * c if a.feature == "hole" else a.nominal - 2 * c
    print(json.dumps(dict(fit=a.fit, nominal=a.nominal, feature=a.feature, radial_clearance=c,
                          size=round(size, 3), source=src, note=DEFAULTS[a.fit][1]), indent=2))


if __name__ == "__main__":
    main()
