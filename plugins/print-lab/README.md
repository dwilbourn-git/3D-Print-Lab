<img src=".claude-plugin/icon.png" alt="Print Lab logo" width="128">

# Print Lab

A Claude plugin for designing and printing FDM parts on any printer with any filament. It sets up a profile of your kit, checks parts before you slice them, assesses whether they survive daily use (with weaker layer bonds accounted for), strips out material the loads do not need, and keeps a print log that turns your results into lessons.

## Install

```
/plugin marketplace add dwilbourn-git/3D-Print-Lab
/plugin install print-lab@print-lab-marketplace
```

Then ask Claude to "set up print lab". The **print-setup** skill asks about your printer, nozzles, slicer, stock process and filaments, and writes a profile to your data folder.

## Optional tools

This plugin contains only instructions and reference data. For exact part checks, joint calculators, stress analysis (FEA), G-code checks and a managed print log, the skills call the `print-lab` command from the separate **Print Lab tools** Python package. Install steps are in the [repository README](https://github.com/dwilbourn-git/3D-Print-Lab#print-lab-tools). Without the tools, the skills still work: Claude reads the reference tables, works the numbers by hand and edits your data files directly, and says when a result was worked out by hand.

## Skills

| Skill | Use it for | Tool commands |
|---|---|---|
| print-setup | First run; new printer, nozzle, slicer or filament | `print-lab setup` |
| design-for-print | Modelling or editing any part to print | `print-lab check` |
| stress-check | "Will it survive daily use?" and every lean iteration | `print-lab beam`, `print-lab fea` |
| joins | Pins, fits, snaps, hinges, dovetails, inserts, glue | `print-lab fits`, `print-lab snap` |
| multicolour-parts | Colours as separate clip-on parts | `print-lab check` |
| slicer-process | Which process settings, brims and supports | `print-lab gcode` |
| filament-settings | Material choice, temperatures, drying, profiles | |
| printer-settings | Hardware, calibration, fetching printed G-code | `print-lab printer` |
| print-troubleshoot | Failed or poor prints | `print-lab gcode` |
| print-log | Recording results; lessons and calibration | `print-lab log` |

## How it thinks

- **Lean by default.** Every design skill follows `shared/lean-loop.md`: name the loads, check, simulate, remove material (big openings, not many small holes), repeat until the next cut would cross the target utilisation.
- **One body per part.** A part that comes out as more than one piece, or is not watertight, fails the check.
- **Layers matter.** Stress checks use separate strengths along and across layers, so orientation is a design choice, not an afterthought.
- **Your results win.** Lessons from your own prints and calibrations override the plugin's reference values, which carry source tags (`shared/sources.md`).
- **Stock first.** Slice from the printer maker's stock process plus a per-filament profile; set an outer brim by hand on tall or narrow parts.

## What it reads, writes and connects to

- **Your data folder** holds your profile, print log, lessons and calibration, outside the plugin so updates never touch them. Its location is `data_dir` in `~/.print-lab/config.json`, or `~/.print-lab/data`. Claude asks before creating it.
- **Your model and G-code files**, when you ask Claude to check them.
- **Your printer**, only if you set a printer address in your profile and ask Claude to fetch status or G-code. The optional tools then contact that printer on your own network (Moonraker API, no login). Nothing else is contacted.
- The plugin sends no data anywhere, needs no accounts or keys, and installs nothing itself.

`examples/profiles/` holds a complete example profile (Creality K2 with CFS, Creality Print, PLA).

## Licence

MIT. See [LICENSE](LICENSE). Reference tables cite their sources in `shared/sources.md`.
