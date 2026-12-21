---
name: filament-settings
description: Advises on filament choice, temperatures, flow, drying and storage, and sets up slicer filament profiles from a TDS. Use when the user adds or changes filament, asks which material suits a part, or a print shows stringing, brittleness or moisture symptoms.
---

# Filament settings

Commands below use the optional Print Lab tools (`print-lab`). If they are not installed, follow `${CLAUDE_PLUGIN_ROOT}/shared/tools.md` instead.

## Steps
1. `print-lab log lessons --skill filament-settings`.
2. Read the profile's `filaments`. New filament: find its TDS (maker's site) and record it with print-setup `add-filament` (nozzle range, bed, drying limit, flow, notes).
3. Material choice for a part: the table in `references/filament.md`, checked against the part's loads and heat (PLA softens about 55 to 60 C).
4. Profiles: base a new slicer filament profile on the maker's own profile for the same material and nozzle, then set TDS temperatures, flow (often about 0.95 for PLA) and max volumetric speed.

## Rules
- The TDS beats generic advice, including drying temperature.
- Stay inside the TDS nozzle range; tune within it in 5 C steps (lower reduces stringing).
- Record user observations ("brittle", "strings at 220") in the filament's `notes`; they feed joins and stress-check margins.
- Material strength overrides for stress-check go in the filament's `props` (only from a TDS or tests).
