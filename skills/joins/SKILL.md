---
name: joins
description: Chooses and sizes joints between 3D printed parts (pins, pegs, press and slide fits, snap fits, bead snaps, dovetails, hinges, bayonets, threads, heat-set inserts, glue) with calculators for clearances and snap strain. Use whenever two printed parts meet, a model is split, or a lid, clip, hinge or fastener is designed.
---

# Joins

## Steps
1. `python "${CLAUDE_PLUGIN_ROOT}/skills/print-log/scripts/log.py" lessons --skill joins` (also shows fit calibration).
2. Choose the family with the 8-question guide in `references/joins.md` section 5.0: how often it comes apart, load and direction, movement, keying, whether the flexing feature can lie flat, material, size and access, looks.
3. Size it:
   - Clearances: `python "${CLAUDE_PLUGIN_ROOT}/skills/joins/scripts/fits.py" <press|push|click|slide|rotate|loose|print-in-place> --nominal D --feature hole|pin` (`fits.py table` lists all). Uses the user's calibration when present.
   - Snap arms: `python "${CLAUDE_PLUGIN_ROOT}/skills/joins/scripts/snap_calc.py" --t T --deflection Y [--length L] [--taper 0.5] [--layers across] [--uses once]`.
   - Load-bearing joins (pins in shear, bosses, glued seams): screen with stress-check.
4. Check the joined parts with `check_part.py`; each piece must still be one body.

## Rules
- Clearances are radial unless stated. Apply after scaling.
- Never bend a snap arm across layers; if it must, halve the allowable strain (the calculator does) or switch to a bead snap or screw.
- Chamfer peg ends and socket mouths 0.4 to 0.5 mm; enable elephant-foot compensation, or bed-side joints come out tight.
- Brittle filaments (check the filament notes): short-travel beads and slotted pins with beads, not long-deflection clips.
- Printed threads under M6 are unreliable; use heat-set inserts for anything assembled repeatedly (holes in `references/joins.md` 5.8).
- No tolerance test logged yet? Suggest one (pins in holes, 0 to 0.6 mm in 0.05 steps) and record results with `log.py calib fit.<fit>_radial_mm`.

## Lean loop (mandatory)
Use as little material as structural integrity allows: size bosses, lugs and arms from the calculators and stress-check rather than adding bulk, then follow `${CLAUDE_PLUGIN_ROOT}/shared/lean-loop.md`. Snap results flagged "well under allowable" mean the arm can be shorter or thinner.
