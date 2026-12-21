---
name: stress-check
description: Assesses whether a 3D printed part survives its daily-use loads (pocket squeeze, being sat on, drops, pinching, twisting, hanging weight, crank torque), accounting for weaker layer bonds, and drives the lean loop that removes material until the part is as light as its loads allow. Use when asked if a part is strong enough, when comparing orientations, and on every lean-material iteration of a design.
---

# Stress check

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill stress-check`.
2. **Loads.** Pick cases from `references/loads.md` that match how the part is used; state each as force, where, and what holds the part. Ask only if use is unclear.
3. **Orientation.** Note which way the layers stack in the printed orientation. Stress across layers (peel) uses about half the strength of stress along them.
4. **Screen (seconds):** `print-lab beam <shape> --load N <dims> --layers along|across [--cycles daily]`. Shapes: cantilever, span, pin, torsion, tension, drop (energy to peak force).
5. **FEA (minutes)** when the shape is not beam-like, the screen is above half the target, or orientations need comparing. Write a cases JSON (see `references/cases-example.json`, selectors by bounding-box fraction) and run
   `print-lab fea part.stl cases.json [--filament NAME] [--edge MM] --out results.json`.
   Part must be in its print orientation; set `build_axis` if layers stack along another axis. Start coarse (default edge = diagonal/50), refine once near the decision. Large P2 models need about 6 GB RAM; run one at a time.
6. **Judge** on `p999` (volume-weighted 99.9th percentile utilisation), not `peak`: peaks sit on sharp corners and load points and are mesh artefacts. Fatigue (`fatigue_util`) counts for loads repeated daily. Verdict vs profile `preferences.lean_target_util` (default 0.5 = safety factor 2).
7. **Report** a table per case: load, governing mode (along layers, layer peel, interlayer shear), p99.9 utilisation, where, verdict. Name the weak point in plain words.

## Lean loop (mandatory for design work)
Use as little material as structural integrity allows. Follow `${CLAUDE_PLUGIN_ROOT}/shared/lean-loop.md`: under target means remove material and re-run; over target means add it only at the hot spot or reorient. Keep iterating design then simulation until the next cut would cross the target, and report mass and worst utilisation per iteration.

## Know the limits
Linear-elastic, assumed strengths (material table in `${CLAUDE_PLUGIN_ROOT}/shared/tools.md`, overridden by filament `props` in the profile). Good for ranking designs and orientations and finding weak spots; not a guarantee. Glued seams, snap arms, threads and impacts deserve a test print. See `references/method.md`.
