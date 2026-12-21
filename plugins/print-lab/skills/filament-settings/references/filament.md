# Filament reference

Tags: [Sn] sources in `shared/sources.md`; [A] author's prints. The user's lessons override these.


| Rule | Source |
|---|---|
| Maker PLA profiles often use flow about 0.95; a custom profile left at 1.0 over-extruded in the author's tests. | [A] |
| Some budget or recycled PLAs feel chalky and brittle; avoid them for snap fits and living hinges, and record it in the filament notes. | [A] |
| Never exceed the TDS nozzle range: 260 C on a 220 to 240 C PLA clogged a nozzle. | [A] |
| Lowest temperature in range reduces stringing; tune in 5 °C steps or a temperature tower. | [S16] |
| Drying (Bambu): PLA 50 to 60 °C 8 h; PETG 60 to 70 °C 8 h; TPU 65 to 75 °C 8 h (required). **Manufacturer TDS wins:** some PLAs say max 40 °C. | [S25] [A] |
| Storage: below 20% RH long term. At ~55% RH filament starts absorbing water within 2 to 12 h. | [S25] |
| Material choice: PLA everyday; PETG for knocks and flexing clips; TPU bendy; ABS/ASA heat and sun (enclosure); nylon for gears and hinges. | [S1] |
| PLA softens at about 60 °C; keep it away from heat. | [S1] |
| Elongation at break: PLA ~8%, ABS ~10%, PETG ~24%, nylon ~100%. Design snaps to 10 to 15% of these. | [S26] |
| PLA is brittle for snap fits and moving parts; prefer PETG where a clip flexes often. | [S4] |
| ABS/ASA shrink on cooling; compensate or joints come out undersized. | [S4] |
| PETG is about 30 to 35% less stiff than PLA. To keep a spring, clip or detent at the same force when moving a PLA design to PETG, scale its thickness by (E_PLA / E_PETG)^(1/3), about +10% (2.2 mm arm became 2.45). | [A] (calculated, not yet printed) |
| Mixed materials in one assembly: PETG for parts that twist, snap or flex (shafts, cranks, clips, sprung arms); PLA for frames that need stiffness. | [A] (design stage) |
| A fresh vacuum-packed PETG roll printed undried on three plates with clean first layers and less stringing than the author's PLA (245 C, 250 C first layer, bed 75 C, flow 0.95, flow limit 10 mm3/s, profile built on the stock generic PETG base). Dry only if symptoms appear, and never above the TDS drying temperature. | [A] (3 plates, one roll) |
| Build a new filament profile on the maker's stock profile for that material and nozzle, then change only what the TDS gives (temperatures, bed, flow limit). Keep the stock fan curve when the TDS fan figure (for example 100%) would cost PETG layer strength. | [A] |
| A proven profile beats a tempting tweak: raising nozzle temperature for strength makes an already stringy filament worse. Change one thing at a time. | [A] |
