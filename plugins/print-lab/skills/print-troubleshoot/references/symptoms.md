# Troubleshooting reference

Tags: [Sn] sources in `shared/sources.md`; [A] author's prints. The user's lessons override these.


| Symptom | Likely causes | Fixes | Source |
|---|---|---|---|
| Spaghetti ~10 min in, small or tall parts | No brim, thin first layer, tiny contacts, islands in mid-air | Stock process, outer brim 5 to 8 mm, lay flat, normal supports | [A] |
| Part knocked off mid-print | Tall/thin, high CoG; nozzle hitting crossing infill; cold nozzle at speed | Brim, slow speed/accel, change infill pattern, raise temp | [S19] |
| Not sticking | Dirty plate, wrong plate type in slicer, low bed temp, level | Soap and water, match plate type, glue, brim, calibrate | [S16] [S19] [S20] |
| Warping | Shrink, cold chamber, high infill | Close lid, less fan, ≤50% infill, gyroid, brim | [S19] |
| Under-extrusion | Clog, too cold, wet filament | Cold pull (cool to half print temp, pull), +5 °C steps, dry | [S16] |
| Stringing | Too hot, travel over gaps, low retraction | Lowest temp, avoid crossing perimeters, tune retraction (bowden ~4 mm; direct drive ~0.8) | [S16] [A] |
| Layer shift | Belts, loose plate | Tension, secure plate | [S16] |
| Rough surface | Vibration, loose belts | Firm surface, tension | [S16] |
| Sagging overhangs | Cooling | Fan max after first layers | [S16] |
| Clog after hot profile | 260 °C on a 220 to 240 filament | Stay in TDS range | [A] |
| Joint too tight | Elephant foot, no chamfer, clearance too small | Chamfer 0.4 to 0.5 at bed, enable elephant-foot comp, +0.05 mm steps | [S4] [S17] |
| Whole plate wrecked a few mm up, one long or narrow part missing from its place | That one part lost adhesion (near the bed edge, narrow contact, brim too small) and was dragged through the others | Print it alone, centred, 10 mm brim, 30 mm/s first layer; keep it off long multi-part plates | [A] |
| Brim expected but none printed | Auto brim computed under its threshold | Search the G-code for `;TYPE:Brim`; set Outer brim only by hand | [A] |
| PETG infill ragged, wisps and small blobs, nozzle coated afterwards | Grid infill crossing itself with a sticky material; infill printed at top speed | Cosmetic if walls are clean: let it finish, then clean the nozzle hot. Next time gyroid infill at about 100 mm/s (fix **untested**). Stop only if a blob builds on the nozzle or the nozzle knocks parts | [A] |
| PETG brim will not come off small parts, or fills slots | Brim-object gap too small for PETG; open-ended slots count as outer edge | File or knife it off; next time gap about 0.25 mm and no brim on small pins (fix **untested**) | [A] |
