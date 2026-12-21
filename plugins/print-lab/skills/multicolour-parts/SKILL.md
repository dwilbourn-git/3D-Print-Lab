---
name: multicolour-parts
description: Designs multicolour 3D prints as separate single-colour parts that clip, slide or press onto a main body (inserts, shells, segmented text, figure details), or plans colour swaps when the user prefers them. Use whenever a print needs more than one colour.
---

# Multicolour parts

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill multicolour-parts`.
2. Read `preferences.multicolour` and `printer.multi_material` from the profile. Default to separate clip-on parts unless the user prefers swaps: no purge waste, no tower, works on any printer, each part in its best orientation.
3. Split by colour into parts that each print flat on their own, with the joint hidden at a colour boundary.
4. Pick retention (ranked): bead snap (0.3 to 0.5 mm bead) > slotted pin with bead > friction (0.08 to 0.12 per side) > glue. Size with the joins skill's `print-lab fits`.
5. Patterns in `references/multicolour.md`: recessed inserts (0.12 per side, recess 1 to 1.5 mm deep, 2.5 mm locating pin), slide-on shells (cavity = body swept along the slide direction, offset 0.2 mm), segmented text (plate with a pocket, letters as one separate part).
6. Run `print-lab check` on every colour part: each must be one watertight body, at least 2 mm in its smallest feature, and lie flat. Tiny parts: scale the model up or merge details.
7. Hand over a part list: part, colour, orientation, retention, mass estimate.

## Lean loop (mandatory)
Use as little material as structural integrity allows. Colour parts are skins, not solids: hollow or thin them to 1.2 mm where they only carry looks, keep the body's structure in the main part, and follow `${CLAUDE_PLUGIN_ROOT}/shared/lean-loop.md` for anything load-bearing.
