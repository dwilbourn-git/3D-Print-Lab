"""print-lab: one command for the Print Lab helper tools.

  print-lab <tool> [args]     run a tool (print-lab <tool> -h for its options)
  print-lab --version

The Print Lab plugin's skills call these tools when they are installed.
"""
import importlib
import sys

from printlab import __version__

TOOLS = {
    "setup": ("setup", "create and edit the profile; point at a data folder"),
    "log": ("log", "print log, lessons and calibration"),
    "check": ("check_part", "printability and one-body checks for STL/3MF parts"),
    "fits": ("fits", "joint clearances, using your calibration"),
    "snap": ("snap_calc", "snap-fit arm strain"),
    "gcode": ("gcode_settings", "show, diff and check settings in printed G-code"),
    "printer": ("printer_api", "status, files and G-code from a Moonraker printer on your network"),
    "beam": ("beam_screen", "seconds-long beam stress screen"),
    "fea": ("fea", "layer-aware finite element stress check"),
}


def usage():
    lines = [__doc__.strip(), "", "Tools:"]
    lines += [f"  {k:<8} {v[1]}" for k, v in TOOLS.items()]
    return "\n".join(lines)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(usage())
        return 0
    if argv[0] == "--version":
        print(f"print-lab {__version__}")
        return 0
    name = argv.pop(0)
    if name not in TOOLS:
        print(f"Unknown tool '{name}'.\n\n{usage()}", file=sys.stderr)
        return 2
    mod = importlib.import_module(f"printlab.commands.{TOOLS[name][0]}")
    sys.argv = [f"print-lab {name}", *argv]
    return mod.main()


if __name__ == "__main__":
    sys.exit(main())
