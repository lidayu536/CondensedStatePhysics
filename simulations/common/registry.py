"""Discover one experiment per model folder without a central registration list."""
from importlib import import_module
from pathlib import Path
import json
from simulations.common.configuration import describe,read_json

ROOT = Path(__file__).resolve().parents[2]
SIMULATIONS = ROOT / "simulations"
DEFAULT_RUN = "20261202_classic_lattice_models"


def discover_cases():
    entries = []
    for folder in sorted(SIMULATIONS.iterdir()):
        if not folder.is_dir() or not (folder / "model.py").is_file():
            continue
        for filename in ("__init__.py", "run.py", "validate.py", "README.md", "config.json"):
            if not (folder / filename).is_file():
                raise ValueError(f"{folder.name}: missing {filename}")
        module = import_module(f"simulations.{folder.name}.run")
        entry = dict(module.CASE, run=module.run, validate_config=module.validate_config)
        entry.update(
            directory=folder.relative_to(ROOT).as_posix(),
            source=(folder / "run.py").relative_to(ROOT).as_posix(),
            model_source=(folder / "model.py").relative_to(ROOT).as_posix(),
            validation_source=(folder / "validate.py").relative_to(ROOT).as_posix(),
            readme=(folder / "README.md").relative_to(ROOT).as_posix(),
            config_source=(folder / "config.json").relative_to(ROOT).as_posix(),
        )
        entry["parameters"]=describe(read_json(folder/"config.json"))
        entries.append(entry)
    entries.sort(key=lambda c: (c.get("order", 999), c["key"]))
    cases = {entry["key"]: entry for entry in entries}
    if len(cases) != len(entries):
        raise ValueError("Duplicate simulation case key")
    return cases


def selected_cases(cases, selection):
    if selection == "all":
        return list(cases.values())
    return [c for c in cases.values()
            if selection in (c["key"], Path(c["directory"]).name)]


def choices(cases):
    return list(dict.fromkeys(["all", *cases, *(Path(c["directory"]).name for c in cases.values())]))


def write_json(path, record):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")
