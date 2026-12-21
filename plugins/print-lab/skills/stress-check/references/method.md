# Method and lessons

## Material model
Transversely isotropic: stiff and strong in the layer plane, weaker across layers. Defaults per material are in the material table in `shared/tools.md` (PLA: E 3200 / 2800 MPa, strengths 40 along layers, 20 layer peel, 15 interlayer shear). Override per filament with `props` in the profile from a TDS or tests.

## Failure modes reported
- **Along layers (tension):** max in-plane principal stress / S_L.
- **Layer peel:** tension normal to the layers / S_T. Usually governs upright parts in bending.
- **Interlayer shear:** shear on the layer plane / S_S. Often governs flat parts in squeeze and bending.
Compression is not checked (printed parts rarely fail that way under daily loads).

## Metrics
- `p999`: volume-weighted 99.9th percentile utilisation; the judged number.
- `peak`: largest single value; inflated at sharp corners, load edges and fixed edges. Do not chase it, but fillet a real sharp internal corner if `p99` is high there too.
- `fatigue_util`: p99.9 x cyclic fraction / fatigue ratio (about 0.3 of static for PLA at 1e6 cycles).
- Drop cases use energy: F = sqrt(2 m g h k), with k from the solved compliance. Conservative (no local crushing or plasticity).

## Validation
The Print Lab tools' test suite checks a 100 x 10 x 10 mm PLA cantilever with 10 N at the tip against beam theory: lying flat and upright both land within about 10% of theory (test allows 15%: the clamped root is a singularity and tetwild meshes vary) (0.15 along layers; 0.30 layer peel), deflection 1.23 mm (theory 1.25). Meshing varies slightly run to run.

## Lessons from the author's wallet study (Dec 2026)
- Upright vs flat shell was roughly a draw overall; on its side was worst (over 1.0 when sat on). Flat won because the spring fingers then bend along layers (146% of strain allowance upright, 53% flat) and because flat prints reliably.
- Weak points were a glued seam if sat on empty (about 200 N), the top corner in a drop, and a 1.8 mm front wall. Glue lines deserve their own check: take seam-plane tension and shear from the stress field.
- Orientation is a design variable. Compare at least the two practical orientations before removing material.

## Lessons from the author's spool rewinder (Dec 2026)
- Stands were 62% of the mass; frames with big openings and no base plate cut the set from about 740 g to about 240 g.
- A truss of many small holes saved far less than expected, because holes add perimeter walls.
- Re-check the critical member (the axle: sag about 0.1 mm, stress about 1.3 MPa under a 1.2 kg spool) after each cut, and watch for new failure modes (light stands slide, so they needed link bars).

- Stand FEA: spool weight 0.006 and filament pull 0.05 of allowable, so normal use was never the risk. A 50 N sideways knock on the wall top reached 0.61 (layer peel at the leg foot, 5.6 mm sway). Always include an accident case for light frames.
- **The torque path was the weak spot, not the frame.** Small drive sections (a 10 mm hex stub, a 10 x 14 mm keyed shaft end) reach about 10 MPa shear at 2 Nm and fail near 3 Nm, below a 5 Nm drill clutch. Screen every section between handle and load with `print-lab beam torsion`.
- FEA and the beam screen treat the part as solid. A slim section at 2 walls and 15% infill is a thin tube: either add walls (4 on shafts and cranks) or derate the result.
- Gearing multiplies jam loads: with a 10:1 reduction, 0.15 Nm at the crank was enough to break the last gear's hub if the mechanism jammed. Fix was a slip clutch set to about a quarter of the breaking torque (sprung-arm stiffness from 3EI/L^3). Not yet proven in print.

## Tooling notes
- Mesh with pytetwild; P2 tets; AMG-preconditioned CG (pyamg). A 920k-dof solve needs about 6 GB.
- Surface traction uses facet quadrature order 4: order 3 for triangles has a negative weight, so never take abs() of quadrature weights.
