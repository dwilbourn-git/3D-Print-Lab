---
name: print-setup
description: Sets up or updates the user's 3D printing profile (printer, nozzles, slicer, baseline process, filaments, design tools, data folder) that every other print-lab skill reads. Use on first use of the plugin, when another print-lab script says no profile exists, or when the user gets a new printer, nozzle, slicer or filament.
---

# Print setup

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

Every print-lab skill reads `profile.json` in the user's data folder. Nothing printer- or filament-specific is built into the plugin; it all comes from here.

Script: `print-lab setup <cmd>`

## Steps

1. Run `print-lab setup status`. It prints the data folder, profile gaps and how many prints are logged.
2. If the user already has a data folder (another computer, a synced drive), run `print-lab setup use "<folder>"` and stop here.
3. If there is no profile, agree a data folder with the user (default `~/.print-lab/data`; suggest one beside their print files so they can see it). Then:
   - `print-lab setup init --data-dir "<folder>"` for a blank profile, or
   - `print-lab setup init --data-dir "<folder>" --example <name>` if an example is close (`print-lab setup examples` lists them; the same profiles are in this plugin's `examples/profiles/`).
4. Ask only for what is missing, in small batches, using `references/questions.md`. Look things up rather than asking where you can (printer build volume, slicer preset folder, filament TDS) and confirm with the user.
5. Write answers with `print-lab setup set <dotted.key> '<json>'` and `print-lab setup add-filament '<json>'`. With the tools installed, never hand-edit the JSON.
6. Run `status` again until `missing` is empty, then `show` and read the profile back in two or three lines.

## Rules

- The baseline process should be the printer maker's stock profile for the nozzle, not a custom one. Custom processes built on generic bases caused every failure in the author's own log.
- Record the filament's TDS ranges and drying limit; the TDS beats generic advice.
- Record anything the user has already learned (such as "this filament is brittle") in the filament's `notes`, and offer to log past prints with the print-log skill so lessons start from real results.
- Updating the plugin never touches the data folder.
