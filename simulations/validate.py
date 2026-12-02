"""Discover independent model checks and verify published outputs."""
import os
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(key, "1")
from pathlib import Path
from importlib import import_module
import argparse
import csv
import json
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simulations.common.registry import DEFAULT_RUN, choices, discover_cases, selected_cases, write_json
from simulations.common.configuration import compatible,read_json


def check_outputs(cases):
    catalog = json.loads((ROOT / "simulations/catalog.json").read_text(encoding="utf-8"))
    assert {c["key"] for c in catalog["cases"]} == set(cases)
    figures, tables = [], []
    for case in catalog["cases"]:
        assert case["limits"] and case["parameters"] and case["command"]
        model_dir = (ROOT / case["directory"]).resolve()
        for field in ("source", "model_source", "validation_source", "readme", "manifest","config_source","effective_config"):
            target = (ROOT / case[field]).resolve()
            assert target.is_relative_to(model_dir) and target.is_file(), target
        config=read_json(ROOT/case["effective_config"])
        assert config==case["config"]
        default=read_json(ROOT/case["config_source"])
        compatible(default,config);cases[case["key"]]["validate_config"](config)
        for filename in case["figures"]:
            path = (ROOT / filename).resolve()
            assert path.is_relative_to(model_dir / "results")
            assert path.is_file() and path.stat().st_size > 1000
            figures.append(filename)
        for filename in case["data"]:
            path = (ROOT / filename).resolve()
            assert path.is_relative_to(model_dir / "results")
            with path.open(encoding="utf-8") as handle:
                rows = list(csv.reader(handle))
            assert len(rows) > 1
            for row in rows[1:]:
                assert len(row) == len(rows[0])
                for value in row:
                    if value:
                        assert np.isfinite(float(value)), (filename, value)
            tables.append(filename)
    assert len(set(figures)) == len(figures)
    assert len(set(tables)) == len(tables)
    return {"cases": len(cases), "figures_png_svg": len(figures), "data_tables": len(tables)}


def main():
    cases = discover_cases()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", "--model", dest="selection", default="all", choices=choices(cases))
    args = parser.parse_args()
    checks = []
    for entry in selected_cases(cases, args.selection):
        folder = Path(entry["directory"]).name
        module = import_module(f"simulations.{folder}.validate")
        metrics = module.validate() or {}
        record = {"name": entry["title"], "model": folder, "passed": True, "metrics": metrics}
        checks.append(record)
        write_json(ROOT / entry["directory"] / "results" / DEFAULT_RUN / "validation.json",
            {"reference_date": "2026-12-02", "passed": True, "checks": [record]})
        print(f"PASS: {folder}", flush=True)
    if args.selection == "all":
        metrics = check_outputs(cases)
        checks.append({"name": "model folders, exported figures and raw data",
                       "passed": True, "metrics": metrics})
        write_json(ROOT / "simulations/validation.json",
            {"reference_date": "2026-12-02", "passed": True, "checks": checks})
    print(f"{len(checks)} scientific and output validation groups passed.")


if __name__ == "__main__":
    main()
