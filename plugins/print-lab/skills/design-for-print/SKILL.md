---
name: design-for-print
description: Designs or modifies parts for FDM 3D printing (new models, edits to downloaded STL/3MF, splitting, scaling, reorienting) and checks them with a printability script before export. Use whenever Claude models, generates or edits geometry intended for a 3D printer, in any CAD tool or Python.
---

# Design for print

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Before designing
1. `print-lab log lessons --skill design-for-print`. The user's lessons beat the defaults below.
2. Read the profile (`print-lab setup show` in print-setup) for build volume, nozzle, filament and CAD tool. No profile: run print-setup first, or proceed with 0.4 mm nozzle and PLA defaults and say so.
3. Ask for, or infer and state, what the part must survive day to day. That drives the lean loop.

## Core rules (details in `references/geometry.md`)
- Walls at least 1.2 mm and never under 2 line widths. Features at least 2 mm.
- Overhangs to 45 degrees from vertical; bridges to 10 mm; chamfer (not fillet) bed-side edges at 45 degrees; teardrop horizontal holes.
- Orientation: big flat face on the bed. Load along the layers, never peeling them. Snap arms, hooks and springs lie flat. Parts that start on tiny contacts or have islands beginning in mid-air fail; lay them flat or split.
- Split parts that will not orient well; key the joint (see joins skill) away from high stress.
- Scale first, then apply joint clearances. Never scale a clearance.
- Each part is one body. A floating piece (such as a drill stub left unfused when a bore cut through its hub) is a hard fail.

## Lean material loop (mandatory)
Use as little material as structural integrity allows. Follow `${CLAUDE_PLUGIN_ROOT}/shared/lean-loop.md`: name loads, build parametrically, check, screen stresses with stress-check, remove material (big openings, not many small holes) or reinforce, repeat until the next cut would cross the target, report mass per iteration.

## Check every export
`print-lab check <files> [--filament NAME] [--json]`
- Exit 1 means a part has more than one body or is not watertight. Fix before handing over.
- It also reports bed contact, narrowest base width, overhang area, thin-wall fraction, a mass estimate and brim advice. Pass brim advice to the user in slicer terms (see slicer-process).
- In Python build scripts, call `printlab.meshcheck.require_one_body(mesh, name)` on every part before export (it comes with the Print Lab tools; without them, check the body count and watertightness yourself).

## Hand-over
List each part with orientation, mass estimate, brim, supports (yes/no and where), and any joins or colour parts. Offer to log it with print-log.
