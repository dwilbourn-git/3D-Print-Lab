"""Locate the user's print-lab data folder.

Order: PRINT_LAB_DATA env var, then "data_dir" in ~/.print-lab/config.json,
then ~/.print-lab/data. The data folder sits outside the plugin so updates
never wipe the user's profile, print log or lessons.
"""
import json
import os
from pathlib import Path

HOME_CFG = Path.home() / ".print-lab" / "config.json"


def data_dir(create=True):
    env = os.environ.get("PRINT_LAB_DATA")
    if env:
        d = Path(env).expanduser()
    elif HOME_CFG.exists():
        d = Path(json.loads(HOME_CFG.read_text(encoding="utf-8"))["data_dir"]).expanduser()
    else:
        d = Path.home() / ".print-lab" / "data"
    if create:
        d.mkdir(parents=True, exist_ok=True)
    return d


def set_data_dir(path):
    """Point ~/.print-lab/config.json at a data folder (used by print-setup)."""
    HOME_CFG.parent.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(HOME_CFG.read_text(encoding="utf-8")) if HOME_CFG.exists() else {}
    cfg["data_dir"] = str(Path(path).expanduser())
    HOME_CFG.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    return data_dir()


def plugin_root():
    return Path(__file__).resolve().parents[2]
