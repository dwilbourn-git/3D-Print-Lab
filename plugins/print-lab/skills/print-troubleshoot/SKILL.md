---
name: print-troubleshoot
description: Diagnoses failed or poor 3D prints (spaghetti, parts knocked off, poor adhesion, warping, stringing, clogs, under-extrusion, tight joints) from symptoms, the printed G-code and the print log. Use when a print fails or looks wrong.
---

# Print troubleshoot

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill print-troubleshoot`, then `print-lab log list --outcome fail` for similar past failures.
2. Get the facts: what failed, at what layer or minute, which part, symptom (spaghetti, lifted, stopped extruding), filament, process, nozzle.
3. **Evidence first:** get the G-code that actually printed (printer-settings `print-lab printer fetch`, or the user's export) and run
   `print-lab gcode check <file>`.
   If a similar print succeeded, `print-lab gcode diff <good> <bad>`: the difference is usually the cause.
4. Check the model with `print-lab check`: small bed contact, tall and narrow, mid-air islands and overhangs explain most early failures.
5. Match symptoms in `references/symptoms.md`. Change one thing per test, starting with the cheapest.
6. Log the outcome and the cause with print-log (`add`, then `observe` the rule it supports).

## Lessons from the author's diagnosis
- A failure "about 10 minutes in" on small or tall parts was adhesion and geometry, not hardware: islands starting in mid-air at layers 2 to 6, and a tall narrow part with no brim (auto brim produced none) knocked loose at layer 53.
- Swapping filament brands did not fix it; comparing the G-code of good and bad prints did. Every failure shared one custom process.
- Suspect settings and geometry before the printer or filament, and prove it with a diff.
