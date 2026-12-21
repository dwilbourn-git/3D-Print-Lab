---
name: print-log
description: Records 3D print outcomes and turns repeated results into lessons the other print-lab skills apply. Use after any print finishes or fails, when the user reports a result, measures a calibration print, or asks what has worked before. Other print-lab skills call its lessons command first.
---

# Print log (learning loop)

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

Script: `print-lab log <cmd>` (data lives in the user's data folder, never in the plugin).

## After a print

1. `print-lab log add --model "<name>" --outcome ok|fail|partial` plus whatever is known: `--filament --process --nozzle --brim --orientation --footprint-mm2 --height-mm --mass-g --fail-layer --symptom --notes --file`. Get footprint, height and mass from `print-lab check` rather than asking.
2. Ask what the print taught, if anything. For each point, find an existing rule with `print-lab log lessons --all` and add evidence (`observe --id L3 --print P12`, or `--against`), or record a new one: `observe --skill <skill> --rule "<one testable sentence>" --print P12`.
3. A candidate becomes a lesson after 2 agreeing prints, or straight away with `--confirmed` when the user states it as fact. If evidence against equals evidence for, it is marked disputed: tell the user.

## Calibration

Tolerance tests, temperature towers and flow tests: `print-lab log calib <key> <value> --note "..."`. Keys in use: `fit.push_radial_mm`, `fit.slide_radial_mm`, `fit.click_radial_mm`, `temp.<filament>`, `flow.<filament>`, `brim.min_contact_mm2`. Calibration overrides source defaults in every skill.

## Using lessons

- Every print-lab skill starts with `print-lab log lessons --skill <its name>`. Lessons from the user's own prints outrank the plugin's reference values; say so when one changes advice.
- `print-lab log report` shows success rates by process, filament and brim, and candidates still waiting for evidence. Use it when the user asks what works.
- `print-lab log export` writes a readable `lessons.md` in the data folder.

## Good rules

One sentence, testable, with numbers and scope: "Parts taller than 3x their narrowest base width need an outer brim of 5 to 8 mm on PLA", not "use brims more".
