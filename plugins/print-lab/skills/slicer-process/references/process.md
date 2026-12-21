# Process reference

Tags: [Sn] sources in `shared/sources.md`; [A] author's prints.

### 2.1 Baseline rule (author's diagnosis, Dec 2026)
- **Start from the printer maker's stock process for the fitted nozzle** (the author's: "0.20mm Standard @Creality K2 0.4 nozzle") and pick the filament profile per filament. Do not build custom processes on generic bases. [A]
- The author's failing custom process had brim 0, auto line widths (first layer about 0.39 mm vs about 0.44 on good prints), no elephant-foot compensation and "support critical regions only" on. Every failure used it; every success used stock. [A]
- **Auto brim can generate no brim** for tall, narrow parts (it skipped a 65 x 17.6 mm footprint, 97 mm tall body, which came loose at layer 53). Set **Outer brim only, 5 to 8 mm**, by hand. [A] Orca-family slicers (Orca, Bambu Studio, Creality Print) skip auto brim when the computed width is under 5 mm. [S22]

### 2.2 Layers, walls, infill
| Setting | Value | Source |
|---|---|---|
| Layer height | 0.2 mm default; 0.12 detail; 0.28 speed | [S1] |
| Walls | 3 walls (~1.2 to 1.35 mm) is the strength default; 3 to 5 for functional parts | [S1] [S17] |
| Wall widths on 0.4 nozzle | 1 = 0.45, 2 = 0.9, 3 = 1.35, 4 = 1.8 mm | [S17] |
| Walls add more strength per gram than infill (bending stress peaks at the surface) | qualitative | [S24] |
| Extrusion width | Slicers default 100 to 120% of nozzle. CNC Kitchen: layer adhesion peaks ~150%; 2 walls at 200% beat 4 walls at 100% (39 vs 33 kg hook). Fine features vanish at 200%+ | [S23] |
| Top/bottom | 4 to 5 solid layers | [S1] |
| Infill: decorative | 10 to 15%, lines or lightning | [S12] |
| Infill: fit checks / general | 20 to 30%, grid or cubic | [S12] [S1] |
| Infill: moderate load | 40 to 50%, gyroid or honeycomb | [S12] |
| Infill: repeated stress | 60 to 80%, gyroid | [S12] |
| Warp-prone or large parts | about 25%, avoid over 50%; gyroid reduces shrinkage | [S19] |
| Crossing infill (grid, triangles) can be hit by the nozzle at speed; use gyroid, rectilinear or lines if knock-offs happen | | [S19] |
| Seam | Aligned or random, hidden on a back corner | [S1] |
| Pattern note | Gyroid is near-isotropic; align strongest infill axis with the load | [S12] |

### 2.3 Brim, skirt, raft
| Rule | Source |
|---|---|
| Brim for tall parts and narrow footprints. Raft for warp-prone materials. Skirt only primes the nozzle. | [S1] |
| Auto brim widens for taller parts on smaller footprints, higher speeds and high-shrink materials. | [S21] [S22] |
| Orca/Creality auto brim: capped at 18 mm; no brim if computed width < 5 mm. Adhesion coefficient PLA 1, PETG 2, TPU 0.5. | [S22] |
| Brim types: Outer (easiest removal), Inner (in holes), Mouse ears (corners only, less material), Painted. | [S22] |
| Tall thin parts with a high centre of gravity: add supports or slow speed/acceleration, or lay flat, or split. | [S19] |
| **Use:** Outer brim only, 5 to 8 mm, for any part taller than ~3x its narrowest base width, or with a first-layer contact under ~300 mm². Mouse ears for sharp corners on wide flat parts. | [A] (threshold is a working estimate, refine with results) |

### 2.3a Plate layout and long prints (author's rewinder, Dec 2026)
| Rule | Source |
|---|---|
| **One part letting go ruins the whole plate.** Do not ride an adhesion-risky part on a long unattended print: a 13-object, 8 h plate was lost at about 4 mm when one axle came off and was dragged through the rest. Print risky parts on their own short plate first. | [A] |
| Keep risky parts in the middle of the bed. The axle that failed was the object nearest the bed edge; a 10 mm margin was not enough. | [A] |
| Long shafts lying on a narrow flat (200 mm long on about 4 mm): own plate, centred, 10 mm outer brim, first layer and first-layer infill at 30 mm/s. | [A] |
| Thin, low parts can share a plate with a tall frame, and can sit inside its open footprint: they finish early. Parts that were complete when a plate failed are usable; partly printed ones only if the missing layers are not functional. | [A] |
| Tall open frames left overnight: outer wall 60, inner 100 mm/s, 3 walls. The filament's flow limit caps the real speed anyway, so slowing walls costs little time. | [A] (one frame, not yet compared with stock speed) |
| **Read the exported G-code header before a long print:** filament and process profile names, nozzle temperature, that `;TYPE:Brim` exists if a brim was meant (auto brim can silently give none), and that the extents including brim sit inside the bed with margin. | [A] |

### 2.4 Supports
| Rule | Source |
|---|---|
| Overhangs up to 45° from vertical print without support; above that usually need it. | [S1] |
| Good printers manage 45 to 60°; strong 360° cooling up to 75°; 0.25 nozzles less than 45°. | [S17] |
| Bridges up to ~10 mm print cleanly; past that they sag. | [S1] |
| Support Z gap about 0.2 mm, interface layers on, XY gap about 60% of wall line width. | [S16] |
| Tree supports use less material than grid. | [S1] |
| Never leave "critical regions only" on for parts that start on tiny contacts or have islands beginning mid-air. | [A] |
| Put supports on non-visible, non-functional faces; let parts cool before removing; PLA snaps off cleanly, PETG stretches. | [S11] |

