---
name: print-troubleshoot
description: Diagnoses failed or poor 3D prints (spaghetti, parts knocked off, poor adhesion, warping, stringing, clogs, under-extrusion, tight joints) from symptoms, the printed G-code and the print log. Use when a print fails or looks wrong.
---

# Print troubleshoot

## Steps
1. `python "${CLAUDE_PLUGIN_ROOT}/skills/print-log/scripts/log.py" lessons --skill print-troubleshoot`, then `log.py list --outcome fail` for similar past failures.
2. Get the facts: what failed, at what layer or minute, which part, symptom (spaghetti, lifted, stopped extruding), filament, process, nozzle.
3. **Evidence first:** get the G-code that actually printed (printer-settings `printer_api.py fetch`, or the user's export) and run
   `python "${CLAUDE_PLUGIN_ROOT}/skills/print-troubleshoot/scripts/gcode_settings.py" check <file>`.
   If a similar print succeeded, `gcode_settings.py diff <good> <bad>`: the difference is usually the cause.
4. Check the model with `check_part.py`: small bed contact, tall and narrow, mid-air islands and overhangs explain most early failures.
5. Match symptoms in `references/symptoms.md`. Change one thing per test, starting with the cheapest.
6. Log the outcome and the cause with print-log (`add`, then `observe` the rule it supports).

## Lessons from the author's diagnosis
- A failure "about 10 minutes in" on small or tall parts was adhesion and geometry, not hardware: islands starting in mid-air at layers 2 to 6, and a tall narrow part with no brim (auto brim produced none) knocked loose at layer 53.
- Swapping filament brands did not fix it; comparing the G-code of good and bad prints did. Every failure shared one custom process.
- Suspect settings and geometry before the printer or filament, and prove it with a diff.
