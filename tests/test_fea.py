"""Validate fea.py and beam_screen.py against beam theory (python tests/test_fea.py)."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import trimesh

ROOT = Path(__file__).resolve().parents[1]
FEA = ROOT / "skills/stress-check/scripts/fea.py"
BEAM = ROOT / "skills/stress-check/scripts/beam_screen.py"


def run(*args):
    env = dict(os.environ, PRINT_LAB_DATA=tempfile.mkdtemp())
    return json.loads(subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, env=env, check=True).stdout)


def main():
    d = Path(tempfile.mkdtemp())
    bar = trimesh.creation.box((100, 10, 10))
    bar.apply_translation((50, 5, 5))
    bar.export(d / "bar.stl")
    for ax, want, mode in (("z", 0.15, "along"), ("x", 0.30, "peel")):
        cases = {"build_axis": ax, "cases": [{"name": "tip",
                 "loads": [{"select": {"frac": [[0.99, 0, 0], [1, 1, 1]], "normal": [1, 0, 0]}, "force": [0, 0, -10]}],
                 "fixed": [{"select": {"frac": [[0, 0, 0], [0.01, 1, 1]], "normal": [-1, 0, 0]}}]}]}
        (d / f"c{ax}.json").write_text(json.dumps(cases))
        r = run(FEA, d / "bar.stl", d / f"c{ax}.json", "--edge", "2.0", "--material", "PLA")["cases"][0]
        assert abs(r["p999"] - want) / want < 0.15, (ax, r)  # clamped-root singularity and mesh variation
        assert mode in r["mode"], r
        print(f"fea build_axis={ax}: p999 {r['p999']} (theory {want}), {r['mode']}, disp {r['max_disp_mm']}")
    b = run(BEAM, "cantilever", "--load", "10", "--length", "100", "--b", "10", "--h", "10", "--material", "PLA")
    assert abs(b["util"] - 0.15) < 1e-6 and abs(b["deflection_mm"] - 1.25) < 0.01, b
    print("beam_screen OK")


if __name__ == "__main__":
    main()
