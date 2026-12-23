# Joins reference

Tags: [Sn] sources in `shared/sources.md`; [A] author's prints. The user's calibration and lessons override everything here.


### 5.0 Choosing a join (decision guide)

Answer these in order; the first "hard" answer usually decides the family, the rest pick the variant.

1. **How often does it come apart?** Never: glue/solvent weld, press fit with crush ribs, snap with 90° return. Occasionally: snap with 45° return, bead snap, dovetail slide, bayonet. Often (10+ times): screws into heat-set inserts, bayonet, printed thread M6+, magnets. [S1] [S15] [S28]
2. **What load, and which way?** Decorative or light: pegs, friction fit, bead snap. Moderate: dovetail, bayonet, PETG snaps. Structural: M5+ bolts or inserts, keyed joint plus epoxy. Keep the load along the layers, never peeling them. [S1] [S9] [S27]
3. **Does it move?** Rotate: pin, knuckle or print-in-place hinge (0.3 gap). Slide: sliding fit 0.15 to 0.25 per side with a detent. Flex repeatedly: living hinge in PETG or PP, not PLA. [S1] [S15]
4. **Must it go one way only?** Use uneven pin spacing, square pegs or a keyed profile. [S8] [S15]
5. **Can the flexing feature lie flat on the bed?** If a snap arm would bend across layers, switch to a bead snap, a pin with bead, or a screw. [S4] [S5] [S28]
6. **Material?** PLA (especially brittle ones): low strain, so short-travel beads and pins with beads rather than long-deflection clips. PETG tolerates real snap fits. [S26] [A]
7. **Size and access?** Features under ~5 mm: pins plus glue, or scale up (small figures printed at 200%). One-sided access: snaps or captive nuts. [S1] [S2] [A]
8. **Looks?** Hidden joints: internal pins, inner snaps, recessed inserts. Visible seams: put them on edges or colour boundaries. [A]

| Use case | Default join | Source |
|---|---|---|
| Colour piece on a figure | Recess + friction 0.12 per side, or slotted pin with bead (0.1 radial) | [A] |
| Swappable parts (figure heads, limbs) | Slotted pin with bead into grooved socket | [A] |
| Box or enclosure lid, rarely opened | Bead snap round the skirt, relief slots | [S15] |
| Lid opened often | Lip + screws into heat-set inserts, or bayonet | [S1] |
| Battery or access door | L or U-shaped cantilever snap printed on its side | [S15] |
| Drawer or sliding lid | Dovetail or V slide, 0.15 to 0.25 per side, detent bump | [S15] [S5] |
| Round container | Threaded lid (pitch 2 to 3 mm) or bayonet | [S15] |
| Hinged lid | Knuckle hinge with 1.75 mm filament pin | [S1] [S15] |
| Large model split to fit the bed | Keyed or zig-zag cut + alignment pegs + epoxy (PLA) | [S9] [S17] |
| Load-bearing bracket | M5+ bolts, or M3/M4 into heat-set inserts | [S1] |
| Posable joint | Ball and socket, 0.3 larger socket, PETG | [S1] [S4] |
| Adjustable angle | Hirth coupling or indexing hinge with M3 bolt | [S1] [S15] |

### 5.1 Fits (FDM, clearance on diameter unless stated)
| Fit | Diametral | Per side | Source |
|---|---|---|---|
| Press (interference) | -0.1 to +0.1 | | [S1] |
| Transition (hand press, removable) | +0.1 to +0.2 | | [S1] |
| Sliding (no wobble) | +0.3 to +0.5 | 0.15 to 0.25 | [S1] |
| Clearance (rotates) | +0.5 to +0.8 | | [S1] |
| Loose | +0.7 to +1.0 | | [S1] |
| General FDM clearance | 0.2 to 0.5 gap; snug 0.2 to 0.3; free slide 0.4 to 0.5 | | [S4] |
| Hole starting point | +0.3 | | [S10] |
| Slide fit (Markforged) | 0.16 | 0.08; 0.15 if face was on supports | [S5] |
| Mating parts | 0.15 to 0.3 | | [S9] |
| FDM necessary tolerance (Formlabs) | 0.5 | | [S14] |
| Nominal snap clearance | 0.5 FDM | | [S2] |
| Movable parts (hinges) | ≥0.3 | | [S17] |
| Print-in-place | 0.3 (0.2 fuses, 0.5 wobbles) | | [S1] [S4] [S15] |
| AllIn default | g = 0.3 diametral, c = 0.15 per side | | [S15] |

**Author's tested values (Creality K2, PLA, 0.4 nozzle; calibrate your own with a tolerance test):** pins in sockets 0.15 mm radial (0.3 diametral) for a push fit, 0.2 radial for slide-in, 0.1 radial plus a bead for a click fit. Proven: swappable figure joints printed at 200% use 0.1 mm radial (head plug d9.42 in socket d9.62, limb pin d5.98 in d6.18, slotted, with bead); figure kit pegs 0.15 radial, flat inserts 0.12 per side. [A]

**Calibrate once:** print a tolerance test (buttons in holes, 0 to 0.9 mm) and note the smallest gap that releases. [S8] Make it a plugin step that writes the result into the learning log.

### 5.2 Pins, pegs and dowels
| Rule | Source |
|---|---|
| Peg length = hole depth minus tolerance; chamfer peg ends (also beats elephant foot). | [S8] [S4] |
| Round pegs allow adjustment; square pegs resist twist. | [S8] |
| Dowels Ø3 x 10 in holes Ø3.15 x 5.5 deep; spares at 2.90. | [S15] |
| Alignment pins Ø3.5 x 5 in holes Ø3.65 x 5.5 (3.75 if tight); 0.4 mm root fillet; uneven spacing (110/125/125°) to key one way. | [S15] |
| Print pegs pointing up so every part sits on a flat face. | [A] |
| Snap pin standard: 7 mm head, 11 mm long; under 5 mm petals are fragile, over 10 mm use a screw. | [S1] |
| Press fit: model at shaft size (±0.1), add crush ribs and chamfers. Crush ribs: bore 0.4 bigger than pin, ribs reaching 0.2 into it. | [S1] |

### 5.3 Snap fits (cantilever)
| Rule | Value | Source |
|---|---|---|
| Strain at root | ε = 1.5 · t · y / L² (y = deflection, t = thickness, L = length) | [S28] |
| Same, as flex | y = 0.67 · ε · L² / t | [S15] |
| Allowable strain PLA | 1.2% working (AllIn); one-time up to ~2.5%; Fictiv lists 4 to 8% (too optimistic for FDM) | [S15] [S28] |
| From elongation at break | 10 to 15% of it (PLA ~0.8 to 1.2%, PETG ~2.4 to 3.6%) | [S26] |
| Z-direction arm | halve allowable strain | [S28] |
| Root fillet | ≥0.5 x root thickness | [S2] [S15] [S28] |
| Min clip width | 5 mm | [S2] |
| Arm example (PLA) | t 1.4 mm, hook 1.0 to 1.2 mm deep, L 10 to 20 mm | [S15] [S6] |
| Lead-in | ~30°; return 45° (releasable) or 90° (permanent) | [S15] |
| Taper | Taper arm thickness or width toward the tip to spread strain | [S6] [S28] |
| Longer arm lowers root stress; lower hook lowers force | | [S6] |
| Orientation | Never bend the arm across layers; print lying flat or on its side | [S4] [S5] |
| Clearance | 0.5 mm FDM | [S2] |

**Worked check (PLA, ε 1.2%):** a 1.4 mm arm needing 1.0 mm deflection needs L ≥ √(1.5 x 1.4 x 1.0 / 0.012) ≈ 13 mm. At 20 mm the strain is 0.5%, comfortable.

### 5.4 Annular and bead snaps (caps, lids, clip-on colour parts)
| Rule | Source |
|---|---|
| Bead height ≈ 1.2% of tube diameter (0.36 mm on 30 mm); lead-in 0.5 mm at 30°; skirt wall 1.2 mm; 4 to 6 relief slots; groove = bead + 0.1. | [S15] |
| Bead lid: bead 0.3 to 0.5 mm, skirt 1.2 to 1.6 mm, relief slots every 20 to 30 mm, stop beads short of corners. | [S15] |
| Detent bump 0.3 to 0.5 mm tall, Ø2 to 4; dimple = bump Ø + gap. | [S15] |
| Friction lid: per-side gap ~0.08 mm, lip 5 to 8 mm tall, 0.5 x 45° chamfer. | [S15] |

### 5.5 Dovetails and slides
| Rule | Source |
|---|---|
| Flare 7 to 10° (cheatsheet) or 45° flanks (AllIn slide); taper 1 to 2° along length for a wedge lock. | [S1] [S4] [S15] |
| Gap at groove floor 0.4; flat-face gap 0.3 to 0.5; tongue 3 to 5 mm tall; 0.5 mm end chamfers. Print flat. | [S15] |
| Round dovetail edges to avoid stress concentration. | [S7] |
| Avoid tongue-and-groove with an overhanging lip; V-profile slides print easily. | [S5] |
| Sliding lid: groove 1.5 to 2 mm deep with a 45° roof, lid 2 mm thick, detent bump. | [S15] |

### 5.6 Hinges
| Type | Key numbers | Source |
|---|---|---|
| Knuckle with filament pin | 4 mm knuckle round 1.75 mm pin; holes 1.8 (outer) / 2.05 (middle); 3+ knuckles (odd); 0.3 gaps; ≥1.2 mm wall round hole | [S1] [S15] |
| Print-in-place | 45° cone pins, gap ≥0.3, knuckle Ø6 to 10, print pin axis flat | [S15] |
| Living hinge | 0.3 to 0.6 mm (0.45 one line); layers across the hinge; PETG or PP for daily use | [S1] [S15] |
| C-clip | mouth 0.85 to 0.9 x pin Ø, wall 1.2 to 1.6 | [S15] |
| Indexing | 90° V teeth, 0.8 to 1.2 mm tall; 12 teeth = 30° steps | [S15] |
| Ball and socket | socket ~0.3 mm larger for free rotation; use a wear-resistant material | [S1] [S4] |

### 5.7 Bayonets and threads
| Rule | Source |
|---|---|
| Bayonet: 3 lugs at 120°, twist 30 to 60°, slot = lug + gap, lugs ≥3 x 3 mm with 45° underside, detent 0.3 to 0.5 mm. Print flat. | [S15] [S1] |
| Printed threads: M2 to M3 fail; M4 to M5 light loads; M6+ reliable. Print screw and nut upright. | [S1] |
| Threaded lids: pitch 2 to 3 mm, 1.5 to 3 turns, ≥1.6 mm wall behind thread, widen in X/Y only. | [S15] |
| Coarse round-profile thread for hand nuts on a shaft printed lying down: 6 mm pitch, 0.35 mm radial clearance. Thread only the length the nut travels. | [A] (**printed**: full PLA nuts on a PETG shaft held a 1 kg spool through a hand-cranked rewind) |
| Parts that rub (nut on thread, hub on shaft) in different materials, for example PLA nut on PETG shaft, are expected to run more freely than same on same. | [A] (PLA on PETG ran smoothly once; same-on-same comparison **untested**) |
| Clean-up before judging a fit: deburr hole edges and brim remnants, pick strings out of thread roots with a knife point, and file only flats and lead-ins. A fit that is still tight after that needs more clearance in the model, not more filing. | [A] |
| Split snap pins printed lying down collect brim in the open slot; the slot must be cut clear or the tip cannot squeeze into its hole. Prefer no brim on such pins (see PETG notes in `slicer-process`). | [A] (printed in PETG; the no-brim fix is **untested**) |

### 5.7a Pins, plugs and sliders in moving mechanisms (author's rewinder, first real use, Dec 2026)
Status words: **printed** = seen on the author's prints; **untested** = a proposed fix that no print has confirmed yet. A later session should confirm or correct the untested ones and update this table.

| Rule | Status | Source |
|---|---|---|
| Running clearance on a 0.4 nozzle: 0.15 mm radial jammed a part that only centres another; a hand-pushed key at 0.1 mm per side went in but seized; a pivot at 0.2 mm radial turned freely but needed a push to seat. | printed | [A] |
| Fix for the above: 0.35 mm radial for running parts, 0.25 mm or more per side for sliding keys. | **untested** | [A] |
| Snap-in parts need a 45 degree lead-in on the edge that enters first; square edges caught on the rim until filed. | printed | [A] |
| Bevel the mouth of hex and keyed sockets by about 1 mm. A burr on the lip trapped a broken shaft that was otherwise loose. | fault printed; bevel **untested** | [A] |
| Studs that carry gears sag mainly from slack, not softness: 0.5 mm of slack over a 10 mm hole lets a 6 mm stud lean about 3 degrees, or 1 mm at 20 mm out. A snap slot running through the root makes it worse. Solid infill alone does not cure it. | sag printed; split between causes calculated | [A] |
| Fix for the above: solid stud with a flange, pulled tight through the wall by a nut, and a thicker journal outside the wall. | **untested** | [A] |
| Snap bumps alone (three, 0.75 mm) do not hold a loaded rotating part along its axis; a slip clutch popped off its hub in use. Block both directions with solid lips or a cap. | fault printed; cap **untested** | [A] |
| Plain cross pins and push-on cranks work loose under vibration. Use a split plug with barbs (1.4 mm prongs, 10 mm free length, 0.45 mm squeeze, about 12 N to pull by calculation). | fault printed; plug **untested** | [A] |
| A square fork on a square guide rod wedges as soon as its carrier sags (0.4 mm was enough by calculation) or turns. Let it touch on rounded ribs and leave about 1 mm elsewhere. | jam printed; ribs **untested** | [A] |
| Cones or clamps threaded straight onto the shaft save a separate nut, but keep the opposite one keyed so that it carries the torque, or the thread can unwind. | **untested** | [A] |

### 5.8 Screws, nuts and inserts
| Rule | Source |
|---|---|
| Clearance hole 0.2 to 0.5 mm over nominal. | [S1] |
| Wall round a screw hole ≥ hole diameter. | [S1] |
| M5 is the smallest that grips plastic directly; M3 strips unless in an insert. | [S1] |
| Self-tapping: triangular hole tangential to screw Ø, filleted corners. | [S10] |
| Heat-set holes: M2 3.2, M2.5/M3 4.0, M4 5.6 to 5.7, M5 6.4 to 6.5. Depth = insert length + 1 mm (or 1.5x length). | [S1] [S10] [S29] |
| CNC Kitchen test: 4.2 mm CAD hole installed best for an insert specified at 4.0 (printer-dependent). | [S29] |
| Boss wall ≥1.6 mm (M3), 2.1 (M4), 2.6 (M5); M3 boss 8 mm. 4 walls; more infill won't fix a thin wall. | [S1] [S29] |
| Iron 10 to 20 °C above print temp (PLA ~225 °C); stop at 90%, press flush with a flat tool. | [S1] [S29] |
| Inserts beat nut pockets and self-tappers for repeated assembly. | [S9] [S1] |

### 5.9 Adhesives and welding
| Rule | Source |
|---|---|
| PLA/PETG: CA glue for light duty, two-part epoxy (24 to 48 h cure) for strength. | [S7] [S9] |
| ABS/ASA: acetone solvent weld. | [S7] [S9] |
| Sand to key and degrease before gluing; maximise glue area (butt joints weakest). | [S9] [S7] |
| Heat-producing adhesives need a looser fit. Hot glue: avoid. | [S7] |
| Soldering-iron weld: temperature-controlled, just above melt. | [S9] |

