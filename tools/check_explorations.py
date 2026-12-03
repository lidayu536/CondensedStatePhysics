"""Check published tutorial commands without running their numerical scans."""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ.setdefault(name,'1')
import argparse
import csv
import html
import json
import math
import re
import shlex
import sys
from copy import deepcopy
from itertools import product
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course.explorations import INVESTIGATIONS, SSH_ARCHIVE
from simulations.common.configuration import compatible,expand_ranges,grid,merge,override,parse_json,read_json
from simulations.common.registry import discover_cases,selected_cases


def main():
    cases=discover_cases()
    assert set(cases)=={t['key'] for t in INVESTIGATIONS}
    page=(ROOT/'explore.html').read_text(encoding='utf-8')
    snippets=re.findall(r'<pre><code>(.*?)</code></pre>',page,re.S)
    commands=list(dict.fromkeys(line.strip() for code in snippets
        for line in html.unescape(code).splitlines()
        if line.strip().startswith('python simulations/run.py ')))
    parser=argparse.ArgumentParser()
    parser.add_argument('--model','--case',dest='model',required=True)
    parser.add_argument('--config',type=Path)
    parser.add_argument('--set',action='append',default=[])
    parser.add_argument('--sweep',action='append',default=[])
    parser.add_argument('--print-config',action='store_true')
    parser.add_argument('--run-name')
    count=0;covered=set()
    for command in commands:
        args=parser.parse_args(shlex.split(command)[2:])
        entries=selected_cases(cases,args.model)
        assert len(entries)==1,command
        entry=entries[0];covered.add(entry['key'])
        assert not (args.print_config and args.sweep),command
        default=read_json(ROOT/entry['config_source'])
        base=merge(default,read_json(ROOT/args.config)) if args.config else deepcopy(default)
        for expression in args.set:override(base,expression)
        axes={}
        for expression in args.sweep:
            key,_,raw=expression.partition('=')
            values=parse_json(raw)
            if isinstance(values,dict):values=grid(values).tolist()
            assert isinstance(values,list) and values and key not in axes,command
            axes[key]=values
        for values in product(*axes.values()):
            config=deepcopy(base)
            for key,value in zip(axes,values):override(config,key+'='+json.dumps(value))
            config=expand_ranges(default,config)
            compatible(default,config);entry['validate_config'](config)
            count+=1
    assert covered==set(cases),f'Missing command coverage: {set(cases)-covered}'
    print(f'PASS: {len(commands)} published commands; {count} valid configurations; all {len(cases)} models. No scans executed.')

    archive=ROOT/SSH_ARCHIVE
    with (archive/'data/parameter_sweep_summary_metrics.csv').open(encoding='utf-8',newline='') as file:
        rows=list(csv.DictReader(file))
    manifest=read_json(archive/'sweep_manifest.json')
    assert manifest['status']=='complete'
    assert len(rows)==len(manifest['points'])==3
    for row,point in zip(rows,manifest['points']):
        config=read_json(ROOT/point['effective_config'])
        assert point['status']=='complete' and config==point['config']
        assert int(row['cells'])==config['cells']
        assert config['ratios']==config['density_ratios']==[0.6]
        assert config['t2']==1 and config['staggered']==0 and not config['periodic']
        assert float(row['min_abs_energy'])==point['metrics']['min_abs_energy']
        assert float(row['max_edge_weight'])==point['metrics']['max_edge_weight']
        spectrum=next(ROOT/name for name in point['data'] if 'spectrum_edge_weight' in name)
        with spectrum.open(encoding='utf-8',newline='') as file:
            energies=sorted(float(r['energy']) for r in csv.DictReader(file))
        mid=len(energies)//2
        assert math.isclose(energies[mid]-energies[mid-1],2*float(row['min_abs_energy']),rel_tol=1e-8)
    slope=math.log(float(rows[-1]['min_abs_energy'])/float(rows[0]['min_abs_energy']))/(int(rows[-1]['cells'])-int(rows[0]['cells']))
    assert abs(slope-math.log(.6))<.002
    print(f'PASS: SSH worked-example inputs and archived values agree; ±E splitting and exponential trend checked (slope {slope:.5f}).')


if __name__=='__main__':main()
