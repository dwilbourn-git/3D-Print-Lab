<img src="assets/logo.png" alt="Print Lab logo" width="128">

# Print Lab

A Claude Code plugin for designing and printing FDM parts on any printer with any filament. It sets up a profile of your kit, checks parts before you slice them, assesses whether they survive daily use (with weaker layer bonds accounted for), strips out material the loads do not need, and keeps a print log that turns your results into lessons.

## Install

```
/plugin marketplace add dwilbourn-git/3d-print-plugin
/plugin install print-lab@print-lab-marketplace
```

Python 3.10+ with the packages in `requirements.txt`:

```
pip install -r requirements.txt
```

The core checks need only numpy, trimesh and manifold3d. `scikit-fem`, `pyamg`, `pytetwild` and `pyvista` are only for full stress analysis (`fea.py`).

Then ask Claude to "set up print lab". The **print-setup** skill asks about your printer, nozzles, slicer, stock process and filaments, and writes a profile to your data folder.

## Skills

| Skill | Use it for | Scripts |
|---|---|---|
| print-setup | First run; new printer, nozzle, slicer or filament | `setup.py` |
| design-for-print | Modelling or editing any part to print | `check_part.py` |
| stress-check | "Will it survive daily use?" and every lean iteration | `beam_screen.py`, `fea.py` |
| joins | Pins, fits, snaps, hinges, dovetails, inserts, glue | `fits.py`, `snap_calc.py` |
| multicolour-parts | Colours as separate clip-on parts | uses `check_part.py` |
| slicer-process | Which process settings, brims and supports | uses `gcode_settings.py` |
| filament-settings | Material choice, temperatures, drying, profiles | |
| printer-settings | Hardware, calibration, fetching printed G-code | `printer_api.py` |
| print-troubleshoot | Failed or poor prints | `gcode_settings.py` |
| print-log | Recording results; lessons and calibration | `log.py` |

## How it thinks

- **Lean by default.** Every design skill follows `shared/lean-loop.md`: name the loads, check, simulate, remove material (big openings, not many small holes), repeat until the next cut would cross the target utilisation.
- **One body per part.** `check_part.py` fails any part that comes out as more than one piece, or is not watertight.
- **Layers matter.** Stress checks use separate strengths along and across layers, so orientation is a design choice, not an afterthought.
- **Your results win.** Lessons from your own prints and calibrations override the plugin's reference values, which carry source tags (`shared/sources.md`).
- **Stock first.** Slice from the printer maker's stock process plus a per-filament profile; set an outer brim by hand on tall or narrow parts.

## Your data

Profile, print log, lessons and calibration live outside the plugin, so updates never touch them:

1. `PRINT_LAB_DATA` environment variable, else
2. `data_dir` in `~/.print-lab/config.json` (set by print-setup), else
3. `~/.print-lab/data`.

`examples/profiles/` holds a complete example profile (Creality K2 with CFS, Creality Print, PLA).

## Tests

```
python tests/test_fea.py     # FEA and beam screen against beam theory
python tests/test_tools.py   # setup, log, part checks, fits, snaps, G-code checks
```

## Licence

MIT. See [LICENSE](LICENSE). Reference tables cite their sources in `shared/sources.md`.
