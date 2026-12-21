---
name: slicer-process
description: Chooses and checks slicer process settings (layer height, walls, infill, brim, supports, speeds) for a part, starting from the printer maker's stock process and the filament's own profile. Use when the user asks how to slice something, which settings to use, or before a print that has failed before.
---

# Slicer process

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill slicer-process`.
2. Read `slicer.*`, `default_nozzle` and the filament from the profile.
3. **Baseline:** the stock process in `slicer.baseline_process` plus the filament's own profile (`slicer_profile`). Change only what the part needs, and name each change.
4. **Per part** (run `print-lab check` for the numbers):
   - Brim: if it advises a brim, tell the user to set **Outer brim only, 5 to 8 mm** by hand. Auto brim in Orca-family slicers can produce none for tall narrow parts.
   - Supports: normal or tree supports where `overhang_mm2` is large; never "critical regions only" on parts with mid-air islands. Prefer reorienting or chamfering to supports.
   - Strength: more walls before more infill (3 walls default, 4 to 5 for loaded parts). Infill 15% for looks, 20 to 30% general, 40 to 50% gyroid for load.
   - Lean: the lowest walls and infill that the stress-check result allows; gyroid 10 to 15% for lightly loaded parts.
5. If a G-code export is available, run `print-lab gcode check <file>` to confirm what will actually print.

## Rules
- Do not build custom processes on generic or other-printer bases; the author's every failure traced to one (brim 0, auto line widths, no elephant-foot compensation).
- Line widths must suit the fitted nozzle; a process built for another nozzle is a common silent fault.
- Speeds and temperatures inside the filament TDS.
- Reference tables: `references/process.md`.
