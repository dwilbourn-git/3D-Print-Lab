---
name: print-setup
description: Sets up or updates the user's 3D printing profile (printer, nozzles, slicer, baseline process, filaments, design tools, data folder) that every other print-lab skill reads. Use on first use of the plugin, when another print-lab script says no profile exists, or when the user gets a new printer, nozzle, slicer or filament.
---

# Print setup

Every print-lab skill reads `profile.json` in the user's data folder. Nothing printer- or filament-specific is built into the plugin; it all comes from here.

Script: `python "${CLAUDE_PLUGIN_ROOT}/skills/print-setup/scripts/setup.py" <cmd>`

## Steps

1. Run `setup.py status`. It prints the data folder, profile gaps and how many prints are logged.
2. If the user already has a data folder (another computer, a synced drive), run `setup.py use "<folder>"` and stop here.
3. If there is no profile, agree a data folder with the user (default `~/.print-lab/data`; suggest one beside their print files so they can see it). Then:
   - `setup.py init --data-dir "<folder>"` for a blank profile, or
   - `setup.py init --data-dir "<folder>" --from "${CLAUDE_PLUGIN_ROOT}/examples/profiles/<file>.json"` if an example is close.
4. Ask only for what is missing, in small batches, using `references/questions.md`. Look things up rather than asking where you can (printer build volume, slicer preset folder, filament TDS) and confirm with the user.
5. Write answers with `setup.py set <dotted.key> '<json>'` and `setup.py add-filament '<json>'`. Never hand-edit the JSON.
6. Run `status` again until `missing` is empty, then `show` and read the profile back in two or three lines.

## Rules

- The baseline process should be the printer maker's stock profile for the nozzle, not a custom one. Custom processes built on generic bases caused every failure in the author's own log.
- Record the filament's TDS ranges and drying limit; the TDS beats generic advice.
- Record anything the user has already learned (such as "this filament is brittle") in the filament's `notes`, and offer to log past prints with the print-log skill so lessons start from real results.
- Updating the plugin never touches the data folder.
