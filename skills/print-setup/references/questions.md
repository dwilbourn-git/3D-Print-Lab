# Setup questions

Ask in batches of three or four. Skip anything already in the profile or that you can look up.

## Printer (`printer.*`, `nozzles`, `default_nozzle`)
- Make and model. Look up build volume (`printer.build_volume_mm` as `[x, y, z]`), enclosure and multi-material unit, then confirm.
- Nozzles owned: `[{"d": 0.4, "count": 2, "status": "ok"}]`. Which one is usually fitted?
- Does the printer expose an API (Moonraker, OctoPrint, PrusaLink, Bambu LAN)? `printer.firmware_api = {"type": "moonraker", "host": "...", "port": 7125}`. Optional; lets troubleshooting fetch the G-code that actually printed.

## Slicer (`slicer.*`)
- Which slicer and version (Creality Print, Orca, Bambu Studio, PrusaSlicer, Cura...).
- Name of the stock process for the usual nozzle, exactly as the slicer shows it (`slicer.baseline_process`).
- Where user presets live (`slicer.preset_dir`), if they want Claude to read them.

## Filaments (`add-filament`)
Per filament, minimum `name` and `material`. Useful extras:
```json
{"name": "Brand PLA Basic", "material": "PLA", "slicer_profile": "Brand PLA Basic",
 "nozzle_c": [200, 220], "bed_c": 60, "dry": {"max_c": 50, "hours": 6},
 "flow": 0.95, "props": {"S_T": 18}, "notes": ["brittle; avoid snap fits"]}
```
`props` overrides the material defaults in `lib/printlab/materials.py` (only when they have TDS or test values). Set `default_filament`.

## Design and files
- `design_tools.cad`: what they model in (Blender, Fusion, OpenSCAD, FreeCAD, CadQuery, Python with trimesh/manifold3d).
- `files_root`: where their print projects live.
- `preferences.multicolour`: single-nozzle clip-on parts, or multi-material swaps.
- `preferences.lean_target_util`: worst-case stress utilisation the lean loop aims for (0.5 = safety factor 2; use 0.33 for anything safety-related).
