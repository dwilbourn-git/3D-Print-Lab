"""Smoke tests for the deterministic tools (python tests/test_tools.py)."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import trimesh

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills"
DATA = tempfile.mkdtemp()
ENV = dict(os.environ, PRINT_LAB_DATA=DATA)


def run(script, *args, ok=True):
    p = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True, env=ENV)
    if ok and p.returncode != 0:
        raise AssertionError(f"{script.name} {args}: {p.stderr}")
    return p


def main():
    run(S / "print-setup/scripts/setup.py", "init", "--from", ROOT / "examples/profiles/creality-k2-cfs-pla.json")
    st = json.loads(run(S / "print-setup/scripts/setup.py", "status").stdout)
    assert st["missing"] == [], st
    run(S / "print-setup/scripts/setup.py", "set", "preferences.lean_target_util", "0.4")

    d = Path(tempfile.mkdtemp())
    a = trimesh.creation.box((20, 20, 20)); a.apply_translation((0, 0, 10)); a.export(d / "ok.stl")
    b = trimesh.creation.cylinder(3, 10); b.apply_translation((0, 0, 40)); (a + b).export(d / "float.stl")
    t = trimesh.creation.box((65, 17.6, 97)); t.apply_translation((0, 0, 48.5)); t.export(d / "tall.stl")
    CP = S / "design-for-print/scripts/check_part.py"
    assert run(CP, d / "ok.stl").returncode == 0
    assert run(CP, d / "float.stl", ok=False).returncode == 1, "floating stub must fail"
    tall = json.loads(run(CP, d / "tall.stl", "--json").stdout)["parts"][0]
    assert tall["brim"].startswith("Outer brim"), tall

    LOG = S / "print-log/scripts/log.py"
    run(LOG, "add", "--model", "wallet body", "--outcome", "fail", "--brim", "none", "--fail-layer", "53")
    run(LOG, "add", "--model", "wallet body", "--outcome", "ok", "--brim", "outer 8")
    run(LOG, "observe", "--skill", "slicer-process", "--rule", "Tall narrow parts need outer brim 5-8 mm", "--print", "P1", "P2")
    assert "L1" in run(LOG, "lessons", "--skill", "slicer-process").stdout
    run(LOG, "calib", "fit.push_radial_mm", "0.12")

    fit = json.loads(run(S / "joins/scripts/fits.py", "push", "--nominal", "6").stdout)
    assert fit["size"] == 6.24 and fit["source"] == "your calibration", fit
    snap = json.loads(run(S / "joins/scripts/snap_calc.py", "--t", "1.4", "--deflection", "1", "--length", "20").stdout)
    assert abs(snap["root_strain"] - 0.00525) < 1e-4, snap

    g = d / "bad.gcode"
    g.write_text("; brim_type = auto_brim\n; brim_width = 0\n; initial_layer_line_width = 0\n"
                 "; support_critical_regions_only = 1\n; nozzle_temperature = 260\n; filament_settings_id = \"3DQF PLA\"\n")
    flags = json.loads(run(S / "print-troubleshoot/scripts/gcode_settings.py", "check", g).stdout)["flags"]
    assert len(flags) >= 4, flags
    print("all tool tests passed")


if __name__ == "__main__":
    main()
