#!/usr/bin/env python3
"""Talk to the printer's API (Moonraker/Klipper for now) using profile printer.firmware_api.

  printer_api.py status                  current job, state, progress, temperatures
  printer_api.py files [--last 20]       recent G-code files on the printer
  printer_api.py fetch NAME [--out DIR]  download the G-code that actually printed

Fetching the printed G-code beats trusting the slicer: it shows the settings that really ran.
Other APIs (OctoPrint, PrusaLink, Bambu LAN) are not wired in yet; use their web UI to download.
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lib"))
from printlab import profile as pf  # noqa: E402


def base():
    api = pf.get(pf.load(), "printer.firmware_api") or {}
    if api.get("type") != "moonraker" or not api.get("host") or "<" in api["host"]:
        sys.exit("printer.firmware_api must be {type: moonraker, host, port}; set it with print-setup.")
    return f"http://{api['host']}:{api.get('port', 7125)}"


def get(path):
    with urllib.request.urlopen(base() + path, timeout=10) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    f = sub.add_parser("files")
    f.add_argument("--last", type=int, default=20)
    g = sub.add_parser("fetch")
    g.add_argument("name")
    g.add_argument("--out", default=".")
    a = ap.parse_args()
    if a.cmd == "status":
        q = "print_stats&virtual_sdcard&extruder&heater_bed"
        print(json.dumps(json.loads(get(f"/printer/objects/query?{q}"))["result"]["status"], indent=2))
    elif a.cmd == "files":
        files = json.loads(get("/server/files/list?root=gcodes"))["result"]
        for x in sorted(files, key=lambda x: -x.get("modified", 0))[: a.last]:
            print(x["path"])
    else:
        data = get("/server/files/gcodes/" + urllib.parse.quote(a.name))
        out = Path(a.out) / Path(a.name).name
        out.write_bytes(data)
        print("Saved", out, len(data), "bytes")


if __name__ == "__main__":
    main()
