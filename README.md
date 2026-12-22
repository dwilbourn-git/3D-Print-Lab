<img src="assets/logo.png" alt="Print Lab logo" width="128">

# Print Lab

A Claude plugin that learns from your 3D prints, so a failure only has to happen once, plus helper tools for designing and printing FDM parts on any printer with any filament. See the [plugin README](plugins/print-lab/README.md) for how the learning works.

| Folder | What it is |
|---|---|
| [`plugins/print-lab/`](plugins/print-lab/) | The plugin: skills, reference data and an example profile. This is the folder submitted to Anthropic's plugin directory. |
| [`tools/`](tools/) | **Print Lab tools**, the optional Python package that gives the skills exact checks, calculators, stress analysis and a managed print log through the `print-lab` command. |

The plugin and the tools are separate because the directory accepts only Markdown, JSON and images from publishers that are not Verified organisations. The plugin works without the tools, with Claude doing the checks by hand.

## Install the plugin

```
/plugin marketplace add dwilbourn-git/3D-Print-Lab
/plugin install print-lab@print-lab-marketplace
```

## Print Lab tools

Python 3.10 or later. From a clone of this repository:

```
pip install ./tools            # part checks, calculators, print log, G-code checks
pip install "./tools[fea]"     # also the finite element stress check
print-lab --version
```

Use `pip install -e ./tools` to keep the command in step with `git pull`. `print-lab` with no arguments lists the tools.

The tools find your data folder from the `PRINT_LAB_DATA` environment variable, else `data_dir` in `~/.print-lab/config.json` (set by `print-lab setup use`), else `~/.print-lab/data`. `print-lab printer` contacts only the printer address in your profile, on your own network.

### Tests

```
python tools/tests/test_tools.py   # setup, log, part checks, fits, snaps, G-code checks
python tools/tests/test_fea.py     # FEA and beam screen against beam theory
```

## Licence

MIT. See [LICENSE](LICENSE).
