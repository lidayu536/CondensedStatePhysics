"""Run examples with model-owned code, checks and dated results.

From the repository root:
  python simulations/run.py
  python simulations/run.py --model ssh
  python simulations/run.py --case ssh_open
  python simulations/run.py --model ssh --run-name 20261202_boundary_scan
"""
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(key, "1")
from pathlib import Path
import argparse
import json
import platform
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import numpy as np
import scipy
import matplotlib
from simulations.common.output import Output
from simulations.common.registry import DEFAULT_RUN, choices, discover_cases, selected_cases, write_json


def provenance():
    return {
        "reference_date": "2026-12-02",
        "units": "Dimensionless; J or t and k_B are set to 1 unless noted.",
        "software": {
            "python": platform.python_version(), "numpy": np.__version__,
            "scipy": scipy.__version__, "matplotlib": matplotlib.__version__,
        },
    }


def update_catalog(cases):
    records = []
    for entry in cases.values():
        manifest = ROOT / entry["directory"] / "results" / DEFAULT_RUN / "run_manifest.json"
        if manifest.is_file():
            records.append(json.loads(manifest.read_text(encoding="utf-8"))["case"])
    write_json(ROOT / "simulations/catalog.json", dict(provenance(), cases=records))


def main():
    cases = discover_cases()
    parser = argparse.ArgumentParser(description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", "--model", dest="selection", default="all", choices=choices(cases))
    parser.add_argument("--run-name", default=DEFAULT_RUN,
        help="Archive name below each model/results/, e.g. 20261202_boundary_scan")
    args = parser.parse_args()
    if not re.fullmatch(r"\d{8}(?:_\d{6})?_[a-z0-9_]+", args.run_name):
        parser.error("--run-name must be YYYYMMDD[_HHMMSS]_english_content_label")
    for entry in selected_cases(cases, args.selection):
        directory = (ROOT / entry["directory"] / "results" / args.run_name).resolve()
        if not directory.is_relative_to((ROOT / entry["directory"] / "results").resolve()):
            parser.error("Output must stay inside the selected model's results/")
        print(f"Running {entry['key']} -> {directory.relative_to(ROOT)} ...", flush=True)
        started = time.perf_counter()
        output = Output(directory)
        entry["run"](output)
        record = {k: v for k, v in entry.items() if k != "run"}
        record.update(figures=output.figure_files, data=output.data_files,
            manifest=(directory / "run_manifest.json").relative_to(ROOT).as_posix(),
            command=f"python simulations/run.py --case {entry['key']}")
        if args.run_name != DEFAULT_RUN:
            record["command"] += f" --run-name {args.run_name}"
        write_json(directory / "run_manifest.json", dict(provenance(), case=record))
        print(f"  Saved {len(output.figure_files)//2} figure(s), "
              f"{len(output.data_files)} data table(s) in {time.perf_counter()-started:.1f}s", flush=True)
    if args.run_name == DEFAULT_RUN:
        update_catalog(cases)
        print("Updated simulations/catalog.json", flush=True)
    else:
        print("Saved a separate archive; the textbook catalog still uses the teaching run.", flush=True)


if __name__ == "__main__":
    main()
