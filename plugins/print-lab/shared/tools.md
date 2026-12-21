# Print Lab tools (optional)

The skills use the `print-lab` command for exact, repeatable checks: part checks, joint calculators, stress analysis, G-code checks and a managed print log. It is a separate Python package, not part of this plugin, so the plugin itself holds only instructions and reference data.

## Check once per session

Run `print-lab --version`.

- **Installed:** use the commands exactly as the skills give them.
- **Not installed:** tell the user once, in one line, that the optional tools add exact part checks, stress analysis and a managed print log, and that install steps are at https://github.com/dwilbourn-git/3D-Print-Lab#print-lab-tools. Do not install anything without the user's go-ahead. Then carry on with the fallbacks below and say which results were worked out by hand.

## Without the tools

| Tool | Do this instead |
|---|---|
| `print-lab setup`, `print-lab log` | Read and write the data folder files directly (formats below). Keep the JSON valid and never delete entries. |
| `print-lab check` | Check the mesh with what the user has (CAD tool, slicer preview, or a short script if they agree): one body, watertight, bed contact, overhangs, thinnest walls. |
| `print-lab fits`, `print-lab snap` | Use the fit table and snap strain formula in the joins skill's `references/joins.md`. |
| `print-lab beam` | Hand-calculate with standard beam formulas (cantilever: stress = 6FL / (b h^2); pin in shear: 4F / (pi d^2) per shear plane; torsion of a round shaft: 16T / (pi d^3)) against the material table below. |
| `print-lab fea` | Not available. Screen by hand and recommend a test print for anything near the target. |
| `print-lab gcode` | Read the settings block at the end of the G-code file (`; key = value` lines) and compare files line by line. |
| `print-lab printer` | Ask the user to download the printed G-code from the printer's own web page or app. |

## Data folder

The data folder sits outside the plugin, so updates never touch it. Its location is `data_dir` in `~/.print-lab/config.json`, or `~/.print-lab/data` if that file does not exist. Ask the user before creating either.

- `profile.json`: the user's kit and preferences, shaped like `${CLAUDE_PLUGIN_ROOT}/examples/profiles/creality-k2-cfs-pla.json`.
- `prints.jsonl`: one JSON object per line: `id` (P1, P2 ...), `date`, `model`, `outcome` (ok, fail or partial), and any of `filament`, `process`, `nozzle`, `brim`, `orientation`, `footprint_mm2`, `height_mm`, `mass_g`, `fail_layer`, `symptom`, `notes`, `file`.
- `lessons.json`: a list of rules: `id` (L1 ...), `skill`, `rule`, `created`, `for` and `against` (print ids), `confirmed` (date or absent), `updated`, `status` (candidate, lesson or disputed). A candidate becomes a lesson after 2 agreeing prints, or when the user states it as fact.
- `calibration.json`: an object keyed by name, such as `fit.push_radial_mm`, each `{"value": ..., "date": ..., "note": ...}`. These override reference values.

## Material table

Conservative printed-part values for screening (MPa; density g/cm3). S_L along layers, S_T layer peel, S_S interlayer shear. A filament's `props` in the profile overrides any value.

| Material | Density | E | S_L | S_T | S_S | Snap strain | Softens (C) |
|---|---|---|---|---|---|---|---|
| PLA | 1.24 | 3200 | 40 | 20 | 15 | 1.2% | 55 |
| PETG | 1.27 | 2000 | 40 | 25 | 18 | 2.4% | 70 |
| ABS | 1.04 | 2000 | 33 | 18 | 13 | 1.5% | 90 |
| ASA | 1.07 | 2000 | 35 | 19 | 14 | 1.5% | 90 |
| PA (nylon) | 1.14 | 1500 | 50 | 30 | 20 | 4% | 80 |
| TPU | 1.21 | 30 | 25 | 12 | 8 | 50% | 60 |

Halve snap strain for arms that bend across layers. Fatigue: about 0.3 of static strength for PLA at a million cycles. Stress screening is not meaningful for TPU; judge it by test prints.
