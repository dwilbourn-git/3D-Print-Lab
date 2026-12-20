#!/usr/bin/env python3
"""print-log: the plugin's memory of what worked and what didn't.

Files in the data folder:
  prints.jsonl      one JSON object per print
  lessons.json      candidate and promoted rules, with evidence
  calibration.json  measured results that override source defaults

Commands:
  log.py add --model M --outcome ok|fail|partial [--filament F --process P --nozzle 0.4
             --brim "outer 8" --orientation flat --footprint-mm2 N --height-mm N --mass-g N
             --fail-layer N --symptom TEXT --notes TEXT --date YYYY-MM-DD --file PATH]
  log.py list [--outcome fail] [--filament F] [--last N]
  log.py observe --skill S (--rule TEXT | --id L3) [--print P7 ...] [--against] [--confirmed]
  log.py lessons [--skill S] [--all]      promoted rules (all = include candidates)
  log.py calib KEY VALUE [--note TEXT]    e.g. calib fit.push_radial_mm 0.15
  log.py report                           success rates and open candidates
  log.py export                           write lessons.md for humans
"""
import argparse
import datetime as dt
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab.paths import data_dir  # noqa: E402

SKILLS = ["printer-settings", "slicer-process", "filament-settings", "design-for-print", "joins",
          "multicolour-parts", "stress-check", "print-troubleshoot", "print-setup"]
PROMOTE_AT = 2  # agreeing prints needed to promote a candidate


def D():
    return data_dir()


def read_prints():
    p = D() / "prints.jsonl"
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


def read_json(name, default):
    p = D() / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def write_json(name, obj):
    (D() / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def status_of(lesson):
    sup, con = len(lesson["for"]), len(lesson["against"])
    if con and con >= sup:
        return "disputed"
    if lesson.get("confirmed") or sup >= PROMOTE_AT:
        return "lesson"
    return "candidate"


def cmd_add(a):
    prints = read_prints()
    rec = {k: v for k, v in dict(
        id=f"P{len(prints) + 1}", date=a.date or dt.date.today().isoformat(), model=a.model,
        outcome=a.outcome, filament=a.filament, process=a.process, nozzle=a.nozzle, brim=a.brim,
        orientation=a.orientation, footprint_mm2=a.footprint_mm2, height_mm=a.height_mm,
        mass_g=a.mass_g, fail_layer=a.fail_layer, symptom=a.symptom, notes=a.notes, file=a.file,
    ).items() if v is not None}
    with (D() / "prints.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec))


def cmd_list(a):
    rows = read_prints()
    if a.outcome:
        rows = [r for r in rows if r.get("outcome") == a.outcome]
    if a.filament:
        rows = [r for r in rows if a.filament.lower() in (r.get("filament") or "").lower()]
    for r in rows[-a.last:]:
        print(json.dumps(r, ensure_ascii=False))


def cmd_observe(a):
    L = read_json("lessons.json", [])
    if a.id:
        les = next((x for x in L if x["id"] == a.id), None)
        if les is None:
            sys.exit(f"No lesson {a.id}")
    else:
        if not a.rule:
            sys.exit("Give --rule or --id")
        les = dict(id=f"L{len(L) + 1}", skill=a.skill, rule=a.rule, created=dt.date.today().isoformat(),
                   **{"for": [], "against": []})
        L.append(les)
    side = "against" if a.against else "for"
    for p in a.print or []:
        if p not in les[side]:
            les[side].append(p)
    if a.confirmed:
        les["confirmed"] = dt.date.today().isoformat()
    les["updated"] = dt.date.today().isoformat()
    les["status"] = status_of(les)
    write_json("lessons.json", L)
    print(json.dumps(les, ensure_ascii=False))


def cmd_lessons(a):
    L = read_json("lessons.json", [])
    calib = read_json("calibration.json", {})
    out = [x for x in L if (a.all or x["status"] == "lesson") and (not a.skill or x["skill"] == a.skill)]
    if not out and not calib:
        print("No lessons yet." + ("" if a.all else " (--all shows candidates)"))
    for x in out:
        tag = "" if x["status"] == "lesson" else f" [{x['status']}]"
        print(f"{x['id']}{tag} ({x['skill']}): {x['rule']}  evidence for {x['for']} against {x['against']}")
    if calib and (not a.skill or a.skill in ("joins", "slicer-process", "filament-settings")):
        print("Calibration (overrides source defaults):")
        for k, v in calib.items():
            print(f"  {k} = {v['value']}  ({v.get('date')}{'; ' + v['note'] if v.get('note') else ''})")


def cmd_calib(a):
    c = read_json("calibration.json", {})
    try:
        val = json.loads(a.value)
    except json.JSONDecodeError:
        val = a.value
    c[a.key] = dict(value=val, date=dt.date.today().isoformat(), note=a.note)
    write_json("calibration.json", c)
    print(a.key, "=", val)


def cmd_report(_a):
    rows = read_prints()
    print(f"{len(rows)} prints logged in {D()}")
    for key in ("process", "filament", "brim"):
        agg = defaultdict(Counter)
        for r in rows:
            agg[r.get(key) or "-"][r.get("outcome")] += 1
        print(f"\nBy {key}:")
        for k, c in sorted(agg.items(), key=lambda kv: -sum(kv[1].values())):
            n = sum(c.values())
            print(f"  {k}: {c.get('ok', 0)}/{n} ok" + (f", {c['fail']} failed" if c.get("fail") else ""))
    L = read_json("lessons.json", [])
    open_ = [x for x in L if x["status"] != "lesson"]
    if open_:
        print("\nWaiting for evidence:")
        for x in open_:
            print(f"  {x['id']} [{x['status']}] {x['rule']}")


def cmd_export(_a):
    L = read_json("lessons.json", [])
    lines = ["# Print lessons", "", f"Generated {dt.date.today().isoformat()} by print-log. Edit with log.py, not here.", ""]
    for s in SKILLS:
        xs = [x for x in L if x["skill"] == s]
        if xs:
            lines += [f"## {s}", ""] + [f"- **{x['status']}** {x['rule']} (for {', '.join(x['for']) or '-'}; against {', '.join(x['against']) or '-'})" for x in xs] + [""]
    (D() / "lessons.md").write_text("\n".join(lines), encoding="utf-8")
    print("Wrote", D() / "lessons.md")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("--model", required=True)
    p.add_argument("--outcome", required=True, choices=["ok", "fail", "partial"])
    for k in ("filament", "process", "brim", "orientation", "symptom", "notes", "date", "file"):
        p.add_argument("--" + k)
    for k in ("nozzle", "footprint-mm2", "height-mm", "mass-g"):
        p.add_argument("--" + k, type=float)
    p.add_argument("--fail-layer", type=int)
    p = sub.add_parser("list")
    p.add_argument("--outcome")
    p.add_argument("--filament")
    p.add_argument("--last", type=int, default=20)
    p = sub.add_parser("observe")
    p.add_argument("--skill", required=True, choices=SKILLS)
    p.add_argument("--rule")
    p.add_argument("--id")
    p.add_argument("--print", nargs="*")
    p.add_argument("--against", action="store_true")
    p.add_argument("--confirmed", action="store_true")
    p = sub.add_parser("lessons")
    p.add_argument("--skill")
    p.add_argument("--all", action="store_true")
    p = sub.add_parser("calib")
    p.add_argument("key")
    p.add_argument("value")
    p.add_argument("--note")
    sub.add_parser("report")
    sub.add_parser("export")
    a = ap.parse_args()
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
