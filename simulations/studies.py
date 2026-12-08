"""Run separately archived, parameterized teaching figure studies.

This never changes the fourteen default model cases or runs during HTML builds.
"""
from pathlib import Path
import argparse
import hashlib
import importlib
import json
import platform
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import numpy
import scipy
import matplotlib
from simulations.common.output import Output
from simulations.common.configuration import read_json,merge as merge_config,compatible,expand_ranges

CATALOG=ROOT/'simulations/study_catalog.json'
SHANGHAI=timezone(timedelta(hours=8))

def modules():
    return {p.parent.name:importlib.import_module(f'simulations.{p.parent.name}.study')
            for p in sorted((ROOT/'simulations').glob('*/study.py'))}

def merge(base,override):
    result=expand_ranges(base,merge_config(base,override))
    compatible(base,result)
    return result

def write_json(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')

def read_rows(directory,stem):
    import csv
    with (directory/'data'/f'{stem}_metrics.csv').open(encoding='utf-8',newline='') as handle:
        return list(csv.DictReader(handle))

def finite_positive(p,*keys):
    import math
    for key in keys:
        if isinstance(p[key],bool) or not isinstance(p[key],(int,float)) or not math.isfinite(p[key]) or p[key]<=0:
            raise ValueError(f'{key} must be finite and positive')

def require(condition,message):
    if not condition:raise ValueError(message)

def check_files(entry):
    for name in [*entry['figures'],*entry['data'],entry['manifest'],entry['validation'],entry['effective_config'],entry['config_source'],entry['source']]:
        target=(ROOT/name).resolve()
        require(target.is_relative_to(ROOT) and target.is_file(),f'Missing/outside study output: {name}')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    available=modules()
    parser.add_argument('--model',choices=['all',*available],default='all')
    parser.add_argument('--config',type=Path)
    parser.add_argument('--run-name',help='New archive label; existing folders are never overwritten')
    parser.add_argument('--validate-only',action='store_true')
    args=parser.parse_args()
    if args.validate_only:
        require(CATALOG.exists(),'No study catalog exists')
        catalog=read_json(CATALOG);reports=[]
        for entry in catalog['studies']:
            if args.model!='all' and entry['model']!=args.model:continue
            check_files(entry)
            directory=(ROOT/entry['manifest']).parent
            p=read_json(directory/'effective_config.json');compatible(p,p)
            available[entry['model']].validate_config(p)
            report=available[entry['model']].validate(directory,p)
            require(report.get('passed') is True,'Study validation did not pass')
            write_json(directory/'validation.json',report)
            manifest=read_json(directory/'run_manifest.json');manifest['validation']=report
            write_json(directory/'run_manifest.json',manifest)
            reports.append(dict(model=entry['model'],**report))
            print('PASS:',entry['model'],json.dumps(report,ensure_ascii=False))
        require(bool(reports),'No selected study archives')
        print(f'Validated {len(reports)} archived studies.')
        return
    require(not args.config or args.model!='all','--config applies to one model')
    name=args.run_name or datetime.now(SHANGHAI).strftime('%Y%m%d_%H%M%S_illustrated_parameter_study')
    require(bool(re.fullmatch(r'\d{8}(?:_\d{6})?_[a-z0-9_]+',name)),'Use YYYYMMDD[_HHMMSS]_english_content_label')
    selected=available if args.model=='all' else {args.model:available[args.model]}
    planned=[]
    for model,module in selected.items():
        config_source=f'simulations/{model}/{module.STUDY["config"]}'
        p=read_json(ROOT/config_source);compatible(p,p)
        if args.config:p=merge(p,read_json(args.config))
        module.validate_config(p)
        directory=ROOT/'simulations'/model/'results'/name
        require(not directory.exists(),f'Archive already exists: {directory}; choose another --run-name')
        planned.append((model,module,p,config_source,directory))
    catalog=json.loads(CATALOG.read_text(encoding='utf-8')) if CATALOG.exists() else {'studies':[]}
    indexed={item['model']:item for item in catalog['studies']}
    for model,module,p,config_source,directory in planned:
        directory.mkdir(parents=True)
        write_json(directory/'effective_config.json',p)
        out=Output(directory)
        metrics=module.run(out,p)
        validation=module.validate(directory,p)
        require(validation.get('passed') is True,f'Validation failed: {model}')
        write_json(directory/'validation.json',validation)
        manifest=dict(model=model,study=module.STUDY['key'],status='complete',
            created_at=datetime.now(SHANGHAI).isoformat(),
            configuration_sha256=hashlib.sha256(json.dumps(p,sort_keys=True).encode()).hexdigest(),
            software=dict(python=platform.python_version(),numpy=numpy.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__),
            effective_config=(directory/'effective_config.json').relative_to(ROOT).as_posix(),
            figures=out.figure_files,data=out.data_files,metrics=metrics,validation=validation)
        write_json(directory/'run_manifest.json',manifest)
        notes={path:module.STUDY['figure_notes'][Path(path).name] for path in out.figure_files if path.endswith('.png')}
        entry={k:v for k,v in module.STUDY.items() if k not in ('config','figure_notes')}
        entry.update(model=model,config_source=config_source,source=f'simulations/{model}/study.py',
            parameters=module.describe(p),effective_config=manifest['effective_config'],
            manifest=(directory/'run_manifest.json').relative_to(ROOT).as_posix(),
            validation=(directory/'validation.json').relative_to(ROOT).as_posix(),
            figures=out.figure_files,data=out.data_files,figure_notes=notes,metrics=metrics)
        indexed[model]=entry
        write_json(CATALOG,dict(scope='Separately archived teaching studies; static builds only read this catalog.',
            studies=[indexed[k] for k in sorted(indexed)]))
        print(f'PASS: {model}: {len(out.figure_files)//2} PNG/SVG groups, {len(out.data_files)} CSV tables; {validation}')

if __name__=='__main__':main()
