"""Load and query the user's printing profile (profile.json in the data folder)."""
import json
from .paths import data_dir
from .materials import props

REQUIRED = [
    "printer.model", "printer.build_volume_mm", "nozzles", "default_nozzle",
    "slicer.name", "slicer.baseline_process", "filaments",
]


def path():
    return data_dir() / "profile.json"


def load(required=True):
    p = path()
    if not p.exists():
        if required:
            raise SystemExit(
                f"No profile at {p}. Run the print-setup skill first "
                "(or copy an example from examples/profiles/).")
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def get(prof, dotted, default=None):
    cur = prof
    for k in dotted.split("."):
        if isinstance(cur, dict) and k in cur:
            cur = cur[k]
        else:
            return default
    return cur


def missing(prof):
    return [k for k in REQUIRED if get(prof, k) in (None, "", [])]


def filament(prof, name=None):
    """Return a filament entry by name (case-insensitive substring), or the default one."""
    fils = prof.get("filaments", [])
    if not fils:
        return None
    if name is None:
        name = prof.get("default_filament")
        if name is None:
            return fils[0]
    n = name.lower()
    for f in fils:
        if f["name"].lower() == n:
            return f
    for f in fils:
        if n in f["name"].lower():
            return f
    return None


def material_props(prof=None, filament_name=None, material=None):
    """Material properties for screening: filament props override family defaults."""
    f = filament(prof, filament_name) if prof else None
    mat = material or (f or {}).get("material") or "PLA"
    return props(mat, (f or {}).get("props"))
