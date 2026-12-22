# Lean material loop

Goal: the lightest part that still survives its daily loads, shown by checks, not guessed. Applies to every design, join and colour part.

**Scale the effort to the stakes.** Decorative or lightly loaded parts (a hook for a tea towel, a cable clip, a figure): part check plus one screen, one iteration, done in seconds. The full loop with FEA is for parts that carry real load, are loaded every day, or would be costly or unsafe to fail. Say which level you chose and why; never run FEA just because it is available.

1. **Loads first.** Name the daily-use loads and the failure that matters (use stress-check's load library). No loads named means no basis for removing material.
2. **Build parametrically** (script or CAD with named dimensions) so each iteration is a number change, not a remodel.
3. **Check:** `print-lab check` must pass (one body, watertight, fits, printable). Note the mass.
4. **Screen:** `print-lab beam` for beam, plate, pin and snap shapes. Run `print-lab fea` when the shape is not beam-like or the screen gives utilisation above half the target.
5. **Decide** against the target utilisation (profile `preferences.lean_target_util`, default 0.5, i.e. safety factor 2):
   - Well under target: remove material. In order of payoff: big openings in lightly loaded webs, then thinner walls toward the minimum, then shorter spans and fewer parts. Do **not** pepper parts with small holes: each hole adds perimeter walls, so at normal infill they save little or add mass.
   - Over target: add material only where the stress is (ribs, gussets, fillets at roots), or reorient so the load runs along the layers instead of peeling them.
6. **Repeat** 3 to 5 until the next removal would cross the target. Stop at diminishing returns (under about 5% saved per iteration).
7. **Report** a short table: iteration, change, mass, worst utilisation and where. Slice the final design for the real mass.
8. **Log** the design with print-log; when printed, log the outcome so the target can be trusted or tightened.

Worked example (author's spool rewinder): solid stands about 740 g, truss walls with small holes 530 g (holes saved little), A-frame walls with big openings and no base plate about 240 g, axle stress re-checked at each step.
