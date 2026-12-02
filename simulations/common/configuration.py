"""Strict JSON configuration, named overrides and reusable numerical grids."""
from copy import deepcopy
import json
import math
from pathlib import Path
import numpy as np


def parse_json(text):
    def reject(value):
        raise ValueError(f"Non-finite JSON value: {value}")
    return json.loads(text,parse_constant=reject)


def read_json(path):
    return parse_json(Path(path).read_text(encoding="utf-8"))


def describe(config):
    """Readable provenance summary; complete values live in the JSON snapshot."""
    fields=[]
    for key,value in config.items():
        if isinstance(value,dict) and {"start","stop","num"}<=set(value):
            text=f'{value["start"]:g}..{value["stop"]:g} ({value["num"]} {value.get("scale","linear")})'
        elif isinstance(value,list) and len(value)>5:
            text=json.dumps(value[:2])+" ... "+json.dumps(value[-2:])+f" ({len(value)} values)"
        else:text=json.dumps(value,ensure_ascii=False)
        fields.append(f"{key}={text}")
    return "; ".join(fields)


def grid(spec):
    """Explicit values or {start, stop, num, scale?, endpoint?}."""
    if isinstance(spec, list):
        if any(isinstance(v,bool) or not isinstance(v,(int,float)) for v in spec):
            raise ValueError("Grid values must be numbers, excluding booleans")
        values=np.asarray(spec,dtype=float)
    elif isinstance(spec, dict):
        unknown=set(spec)-{"start","stop","num","scale","endpoint"}
        if unknown or not {"start","stop","num"}<=set(spec):
            raise ValueError(f"Invalid grid fields: {spec}")
        n=spec["num"]
        if any(isinstance(spec[key],bool) or not isinstance(spec[key],(int,float)) for key in ("start","stop")):
            raise ValueError("Grid bounds must be numbers")
        if isinstance(n,bool) or not isinstance(n,int) or n<1:
            raise ValueError("grid.num must be a positive integer")
        endpoint=spec.get("endpoint",True)
        if not isinstance(endpoint,bool):raise ValueError("grid.endpoint must be boolean")
        if spec.get("scale","linear")=="log":
            if min(spec["start"],spec["stop"])<=0:raise ValueError("Log grid requires positive bounds")
            values=np.geomspace(spec["start"],spec["stop"],n,endpoint=endpoint)
        elif spec.get("scale","linear")=="linear":
            values=np.linspace(spec["start"],spec["stop"],n,endpoint=endpoint)
        else:raise ValueError("grid.scale must be linear or log")
    else:raise ValueError("A grid must be a value list or range object")
    if values.ndim!=1 or not len(values) or not np.isfinite(values).all():
        raise ValueError("Grid must contain finite numerical values")
    return values


def compatible(default,value,path="config"):
    if isinstance(default,dict) and {"start","stop","num"}<=set(default):
        grid(value);return
    if isinstance(default,dict):
        if not isinstance(value,dict) or set(value)!=set(default):
            raise ValueError(f"{path}: expected fields {sorted(default)}")
        for key in default:compatible(default[key],value[key],f"{path}.{key}")
    elif isinstance(default,bool):
        if not isinstance(value,bool):raise ValueError(f"{path}: expected boolean")
    elif isinstance(default,int):
        if isinstance(value,bool) or not isinstance(value,int):raise ValueError(f"{path}: expected integer")
    elif isinstance(default,float):
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):
            raise ValueError(f"{path}: expected finite number")
    elif isinstance(default,list):
        if not isinstance(value,list) or not value:raise ValueError(f"{path}: expected nonempty list")
        if default:
            for item in value:compatible(default[0],item,path+"[]")
    elif isinstance(default,str):
        if not isinstance(value,str):raise ValueError(f"{path}: expected string")
    elif default is None:
        if value is not None and (isinstance(value,bool) or not isinstance(value,int)):
            raise ValueError(f"{path}: expected integer or null")


def expand_ranges(default,value):
    """Allow a range object wherever a numerical value list is expected."""
    if isinstance(default,list) and default and isinstance(default[0],(int,float)) and not isinstance(default[0],bool):
        if isinstance(value,dict):
            values=grid(value).tolist()
            if isinstance(default[0],int):
                if any(not float(v).is_integer() for v in values):raise ValueError("Integer parameter range produced fractional values")
                values=[int(v) for v in values]
            return values
    if isinstance(default,dict) and isinstance(value,dict) and not {"start","stop","num"}<=set(default):
        return {key:expand_ranges(default[key],item) if key in default else item for key,item in value.items()}
    return value


def override(config,expression):
    key,separator,value=expression.partition("=")
    if not separator:raise ValueError("Overrides use dotted.path=JSON_VALUE")
    parts=key.split(".");target=config
    for part in parts[:-1]:
        if not isinstance(target,dict) or part not in target:raise ValueError(f"Unknown parameter: {key}")
        target=target[part]
    optional_grid=isinstance(target,dict) and {"start","stop","num"}<=set(target) and parts[-1] in ("scale","endpoint")
    if not isinstance(target,dict) or (parts[-1] not in target and not optional_grid):raise ValueError(f"Unknown parameter: {key}")
    target[parts[-1]]=parse_json(value)
    return key


def merge(default,partial):
    result=deepcopy(default)
    if not isinstance(partial,dict):raise ValueError("Config file must contain an object")
    if {"start","stop","num"}<=set(default):
        if set(partial)-{"start","stop","num","scale","endpoint"}:raise ValueError("Unknown grid parameter")
        result.update(deepcopy(partial));return result
    for key,value in partial.items():
        if key not in result:raise ValueError(f"Unknown parameter: {key}")
        if isinstance(value,dict) and isinstance(result[key],dict):
            result[key]=merge(result[key],value)
        else:result[key]=deepcopy(value)
    return result


def positive(p,*keys,zero=False):
    for key in keys:
        if p[key]<0 or (not zero and p[key]==0):raise ValueError(f"{key} must be {'nonnegative' if zero else 'positive'}")


def sizes(values,minimum=2,even=False):
    if not values or any(isinstance(n,bool) or not isinstance(n,int) or n<minimum or (even and n%2) for n in values):
        raise ValueError(f"Sizes must be integers >= {minimum}"+(" and even" if even else ""))


def bounded(value,lo,hi,name):
    if not lo<=value<=hi:raise ValueError(f"{name} must be between {lo} and {hi}")


def solver(p):
    positive(p,"tol","dense_cutoff");positive(p,"seed",zero=True)
    if p["maxiter"] is not None and p["maxiter"]<1:raise ValueError("maxiter must be positive or null")
