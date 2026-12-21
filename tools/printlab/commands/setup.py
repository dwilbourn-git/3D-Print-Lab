#!/usr/bin/env python3
"""print-setup: create and edit the user's print-lab profile.

  print-lab setup status                      data folder, profile gaps, log size
  print-lab setup init [--data-dir D] [--example NAME | --from PROFILE.json]
  print-lab setup examples                    list bundled example profiles
  print-lab setup use DATA_DIR                point this computer at an existing data folder
  print-lab setup set KEY VALUE               dotted key; VALUE parsed as JSON if possible
  print-lab setup add-filament JSON           add or replace a filament by name
  print-lab setup show                        print the profile
"""
import argparse
import json
import sys
from pathlib import Path

from printlab import paths, profile

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"

TEMPLATE = {
    "schema": 1,
    "printer": {"model": "", "build_volume_mm": [], "enclosed": None, "multi_material": None,
                "firmware_api": None, "notes": []},
    "nozzles": [],
    "default_nozzle": None,
    "slicer": {"name": "", "version": "", "baseline_process": "", "preset_dir": "", "notes": []},
    "filaments": [],
    "default_filament": None,
    "design_tools": {"cad": [], "python": ["trimesh", "manifold3d"]},
    "files_root": "",
    "preferences": {"lean_target_util": 0.5, "multicolour": "", "units": "mm"},
}


def save(prof):
    p = profile.path()
    p.write_text(json.dumps(prof, indent=2, ensure_ascii=False), encoding="utf-8")
    return p


def parse(v):
    try:
        return json.loads(v)
    except json.JSONDecodeError:
        return v


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    i = sub.add_parser("init")
    i.add_argument("--data-dir")
    i.add_argument("--from", dest="src", help="profile JSON file to start from")
    i.add_argument("--example", help="bundled example profile name (see 'examples')")
    i.add_argument("--force", action="store_true")
    s = sub.add_parser("set")
    s.add_argument("key")
    s.add_argument("value")
    f = sub.add_parser("add-filament")
    f.add_argument("json")
    sub.add_parser("show")
    sub.add_parser("examples")
    u = sub.add_parser("use")
    u.add_argument("data_dir")
    a = ap.parse_args()

    if a.cmd == "use":
        paths.set_data_dir(a.data_dir)
        a.cmd = "status"

    if a.cmd == "init":
        if a.data_dir:
            paths.set_data_dir(a.data_dir)
        p = profile.path()
        if p.exists() and not a.force:
            sys.exit(f"Profile already exists at {p}; use set/add-filament, or --force.")
        src = Path(a.src) if a.src else (EXAMPLES / f"{a.example}.json" if a.example else None)
        if src and not src.exists():
            sys.exit(f"No such profile: {src}")
        prof = json.loads(src.read_text(encoding="utf-8")) if src else dict(TEMPLATE)
        prof.pop("_example_note", None)
        print("Wrote", save(prof))
        a.cmd = "status"

    if a.cmd == "status":
        prof = profile.load(required=False)
        d = paths.data_dir()
        log = d / "prints.jsonl"
        out = {
            "data_dir": str(d),
            "profile": str(profile.path()) if prof else None,
            "missing": profile.missing(prof) if prof else profile.REQUIRED,
            "filaments": [x["name"] for x in prof.get("filaments", [])],
            "prints_logged": sum(1 for _ in log.open(encoding="utf-8")) if log.exists() else 0,
        }
        print(json.dumps(out, indent=2))
    elif a.cmd == "set":
        prof = profile.load()
        cur = prof
        keys = a.key.split(".")
        for k in keys[:-1]:
            cur = cur.setdefault(k, {})
        cur[keys[-1]] = parse(a.value)
        save(prof)
        print(f"{a.key} = {json.dumps(cur[keys[-1]])}")
    elif a.cmd == "add-filament":
        prof = profile.load()
        fil = json.loads(a.json)
        if "name" not in fil or "material" not in fil:
            sys.exit("Filament needs at least name and material.")
        prof["filaments"] = [x for x in prof.get("filaments", []) if x["name"] != fil["name"]] + [fil]
        save(prof)
        print("Saved filament", fil["name"])
    elif a.cmd == "examples":
        for x in sorted(EXAMPLES.glob("*.json")):
            print(x.stem)
    elif a.cmd == "show":
        print(json.dumps(profile.load(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
