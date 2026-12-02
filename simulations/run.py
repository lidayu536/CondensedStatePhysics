"""Run configured models and Cartesian parameter sweeps from the repository root."""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ.setdefault(key,"1")
from pathlib import Path
from copy import deepcopy
from datetime import datetime,timezone,timedelta
from itertools import product
import argparse,json,platform,re,sys,time
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import numpy as np
import scipy,matplotlib
from simulations.common.output import Output,plt
from simulations.common.registry import DEFAULT_RUN,choices,discover_cases,selected_cases,write_json
from simulations.common.configuration import compatible,describe,expand_ranges,grid,merge,override,parse_json,read_json


def provenance():
    return {"reference_date":"2026-12-02","units":"Model energy/length units; k_B=1. See effective_config.json and model README.",
        "software":{"python":platform.python_version(),"numpy":np.__version__,
                    "scipy":scipy.__version__,"matplotlib":matplotlib.__version__}}


def update_catalog(cases):
    records=[]
    for entry in cases.values():
        manifest=ROOT/entry["directory"]/"results"/DEFAULT_RUN/"run_manifest.json"
        if manifest.is_file():records.append(read_json(manifest)["case"])
    write_json(ROOT/"simulations/catalog.json",dict(provenance(),cases=records))


def execute(entry,config,directory,args):
    directory.mkdir(parents=True,exist_ok=True)
    snapshot=directory/"effective_config.json";write_json(snapshot,config)
    out=Output(directory)
    record={k:v for k,v in entry.items() if k not in ("run","validate_config")}
    record.update(config=config,effective_config=snapshot.relative_to(ROOT).as_posix(),
        parameters=describe(config),
        manifest=(directory/"run_manifest.json").relative_to(ROOT).as_posix(),
        arguments=args,command=f"python simulations/run.py --case {entry['key']}")
    if directory.name!=DEFAULT_RUN:
        stamp=datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
        record["command"]+=f" --config {snapshot.relative_to(ROOT).as_posix()} --run-name {stamp}_replay"
    started=time.perf_counter()
    try:
        metrics=entry["run"](out,config) or {}
        if any(isinstance(v,(int,float)) and not np.isfinite(v) for v in metrics.values()):
            raise ValueError("Non-finite summary metric")
        record.update(metrics=metrics,status="complete")
    except Exception as error:
        record.update(status="failed",error=f"{type(error).__name__}: {error}")
        raise
    finally:
        record.update(figures=out.figure_files,data=out.data_files)
        write_json(directory/"run_manifest.json",dict(provenance(),case=record))
    print(f"  Saved {len(out.figure_files)//2} figure(s), {len(out.data_files)} table(s) "
          f"in {time.perf_counter()-started:.1f}s",flush=True)
    return record


def summarize(directory,axes,records):
    out=Output(directory)
    metrics=sorted(set.intersection(*(set(r["metrics"]) for r in records)))
    headers=["point",*axes,*metrics]
    rows=[]
    for i,record in enumerate(records):
        values=[json.dumps(v,ensure_ascii=False) for v in record["sweep_values"]]
        rows.append([i,*values,*(record["metrics"][name] for name in metrics)])
    out.data("parameter_sweep_summary",headers,rows)
    numeric_axes=all(all(isinstance(v,(int,float)) and not isinstance(v,bool) for v in values) for values in axes.values())
    if metrics and numeric_axes and 1<=len(axes)<=2:
        fig,plots=plt.subplots(len(metrics),1,figsize=(8,3.7*len(metrics)),squeeze=False,layout="constrained")
        names=list(axes)
        for panel,metric in zip(plots[:,0],metrics):
            if len(axes)==1:
                x=[r["sweep_values"][0] for r in records];y=[r["metrics"][metric] for r in records]
                order=np.argsort(x);panel.plot(np.array(x)[order],np.array(y)[order],"o-")
            else:
                xs=sorted(axes[names[0]]);ys=sorted(axes[names[1]]);z=np.empty((len(ys),len(xs)))
                for r in records:z[ys.index(r["sweep_values"][1]),xs.index(r["sweep_values"][0])]=r["metrics"][metric]
                plot=panel.pcolormesh(xs,ys,z,shading="nearest");fig.colorbar(plot,ax=panel,label=metric)
                panel.set_ylabel(names[1])
            panel.set(xlabel=names[0],title=metric.replace("_"," "))
            if len(axes)==1:panel.set_ylabel(metric)
        out.figure("parameter_dependence_summary",fig)
    write_json(directory/"sweep_manifest.json",dict(provenance(),status="complete",axes=axes,
        points=records,summary_data=out.data_files,summary_figures=out.figure_files))


def main():
    cases=discover_cases()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case","--model",dest="selection",default="all",choices=choices(cases))
    parser.add_argument("--config",type=Path,help="Partial or full JSON configuration for one model")
    parser.add_argument("--set",action="append",default=[],metavar="KEY=JSON",help="Override a parameter; nested paths use dots")
    parser.add_argument("--sweep",action="append",default=[],metavar="KEY=JSON",help="Value list or grid; repeated axes form a Cartesian product")
    parser.add_argument("--print-config",action="store_true",help="Print resolved configuration without running")
    parser.add_argument("--run-name",help="YYYYMMDD[_HHMMSS]_english_content_label")
    args=parser.parse_args()
    entries=selected_cases(cases,args.selection)
    custom=bool(args.config or args.set or args.sweep)
    if len(entries)!=1 and (custom or args.print_config):parser.error("Choose one --model when using config, overrides or sweeps")
    if args.print_config and args.sweep:parser.error("--print-config resolves one configuration; omit --sweep")
    axes={}
    try:
        for expression in args.sweep:
            key,separator,raw=expression.partition("=")
            if not separator or key in axes:raise ValueError("Sweep axes must be unique KEY=JSON expressions")
            values=parse_json(raw)
            if isinstance(values,dict):
                values=[int(v) if float(v).is_integer() else float(v) for v in grid(values)]
            if not isinstance(values,list) or not values:raise ValueError("Sweep must contain a nonempty value list")
            if len({json.dumps(v,sort_keys=True) for v in values})!=len(values):raise ValueError("Sweep values must be unique")
            axes[key]=values
        plans=[]
        for entry in entries:
            default=read_json(ROOT/entry["config_source"])
            base=merge(default,read_json(args.config)) if args.config else deepcopy(default)
            for expression in args.set:override(base,expression)
            combinations=list(product(*axes.values())) if axes else [()]
            points=[]
            for values in combinations:
                config=deepcopy(base)
                for key,value in zip(axes,values):override(config,key+"="+json.dumps(value,allow_nan=False))
                config=expand_ranges(default,config)
                compatible(default,config);entry["validate_config"](config)
                points.append((config,list(values)))
            plans.append((entry,points))
        if args.print_config:
            print(json.dumps(plans[0][1][0][0],ensure_ascii=False,indent=2));return
        run_name=args.run_name
        if run_name is None:
            run_name=datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d_%H%M%S_parameter_scan") if custom else DEFAULT_RUN
        if not re.fullmatch(r"\d{8}(?:_\d{6})?_[a-z0-9_]+",run_name):
            raise ValueError("--run-name must be YYYYMMDD[_HHMMSS]_english_content_label")
        if custom and run_name==DEFAULT_RUN:raise ValueError("Use a separate run name for custom parameters")
        for entry,_ in plans:
            directory=(ROOT/entry["directory"]/"results"/run_name).resolve()
            if not directory.is_relative_to((ROOT/entry["directory"]/"results").resolve()):raise ValueError("Invalid model result path")
            if run_name!=DEFAULT_RUN and directory.exists():raise ValueError(f"Archive already exists: {directory}; choose a new --run-name")
    except (ValueError,TypeError,KeyError,OverflowError,OSError) as error:parser.error(str(error))
    for entry,points in plans:
        directory=ROOT/entry["directory"]/"results"/run_name
        records=[]
        for index,(config,values) in enumerate(points):
            target=directory/"points"/f"point_{index:04d}" if axes else directory
            print(f"Running {entry['key']} ({index+1}/{len(points)}) -> {target.relative_to(ROOT)}",flush=True)
            record=execute(entry,config,target,sys.argv[1:]);record["sweep_values"]=values;records.append(record)
        if axes:summarize(directory,axes,records)
    if run_name==DEFAULT_RUN:update_catalog(cases)
    print("Updated teaching catalog." if run_name==DEFAULT_RUN else "Saved separate parameter archive; teaching catalog unchanged.",flush=True)


if __name__=="__main__":main()
