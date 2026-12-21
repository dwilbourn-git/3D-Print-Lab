---
name: printer-settings
description: Covers printer hardware setup and maintenance (nozzle swaps, calibration, bed adhesion, firmware settings) and fetches the G-code that actually printed from the printer's API. Use for hardware questions, calibration, after moving or updating the printer, or when a print's real settings need checking.
---

# Printer settings

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill printer-settings`.
2. Read `printer.*`, `nozzles` and `default_nozzle` from the profile, including `printer.notes`.

## Checklist
- **Nozzle:** the printer's configured nozzle size must match what is fitted, and so must the slicer printer profile. Mismatches print silently with wrong line widths.
- **Calibrate** (the printer's own routine: flow, first layer, input shaping) after changing filament type, moving the printer or updating firmware. Skippable for repeats that already worked.
- **Plate:** wash with dish soap and water; fingerprints are a top cause of adhesion failure. Match the plate type in the slicer.
- **Nozzle clean:** residue on the nozzle can upset homing and give a high first layer. Check it after every PETG print: PETG creeps up the outside of the nozzle and must be wiped off hot before the next job.
- **Clogs:** cold pull (heat, cool to about half print temperature, pull); check temperatures were inside the TDS.
- **Blocked or worn nozzle:** mark it in the profile (`print-lab setup set nozzles ...`) so no skill suggests it.

## Printer API
If `printer.firmware_api` is set (Moonraker supported): `print-lab printer status|files|fetch NAME --out DIR`. Fetch the G-code that printed before diagnosing a failure; then check it with print-troubleshoot's `print-lab gcode`.
