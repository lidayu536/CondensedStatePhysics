"""Integration checks: nondefault physics, deterministic runs, CLI sweeps and replay."""
import os
for name in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ.setdefault(name,"1")
from pathlib import Path
from copy import deepcopy
from tempfile import TemporaryDirectory
import hashlib,json,shutil,subprocess,sys,uuid
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
import numpy as np
from simulations.common.configuration import compatible,expand_ranges,grid,merge,override,read_json
from simulations.common.output import Output
from simulations.common.registry import discover_cases,write_json
from simulations.common.validation import close

PATCHES={
 "ising_1d":{"J":1.3,"h":.2,"temperatures":[.7,1.4,2.2],"correlation_temperatures":[1.1],"max_distance":4},
 "tfim":{"J":1.7,"periodic":False,"sizes":[4],"g":[.4,.9,1.4],"include_critical":False,"levels":5},
 "xxz":{"J":1.4,"h":.2,"periodic":False,"sizes":[4],"nup":1,"delta":[.2,.8],"correlation_size":4,"correlation_delta":[.5],"max_distance":2},
 "xy_chain":{"J":1.3,"h":.2,"sizes":[4,6],"band_gammas":[.4],"gamma":[.2,.7],"k":{"start":-3.1,"stop":3.1,"num":15},"spin_check_max_size":4},
 "ssh":{"cells":6,"t2":1.4,"staggered":.3,"periodic":True,"ratios":[.4,1.,1.6],"density_ratios":[.5],"edge_orbitals":1,"density_states":1},
 "anderson_1d":{"t":1.4,"sizes":[12,16],"disorder":[.2,2.],"samples":3,"states_per_sample":3,"seed":72,"wave_size":12,"wave_disorder":[.2],"wave_seed":14,"target_energy":.6},
 "kitaev":{"L":8,"t":1.2,"delta":.3,"periodic":True,"mu":[-.4,.5,1.1],"density_mu":[.5],"edge_sites":1,"density_states":2},
 "hubbard":{"t":1.3,"L":4,"periodic":False,"nup":2,"ndown":1,"add_spin":"down","remove_spin":"up","U":[0.,2.],"dimer_U":[0.,2.,5.]},
 "square_lattice":{"t":2.,"k_mesh":24,"contour_tprime":.6,"tprime":[.8],"contour_levels":[-2.,0.,2.],"dos_edges":{"start":-2.,"stop":2.,"num":17},"data_stride":3},
 "graphene":{"t":1.7,"bond_length":1.4,"hopping_ratios":[1.,1.2,.8],"masses":[.1],"path":["K","Gamma","M"],"path_points":8,"cut_direction":[1,1],"cut_q":{"start":-.1,"stop":.1,"num":9},"cut_mass":.1},
 "ising_2d":{"J":1.4,"h":.2,"periodic":False,"sizes":[5],"temperatures":[1.7,3.],"chains":2,"seed":13,"burn":20,"sweeps":80,"thin":2,"block_size":10,"initial":"up","snapshot_temperatures":[1.7],"reference_points":20},
 "xy_2d":{"J":1.3,"pair_radius":8,"positions":[[-2.5,.5],[2.5,.5]],"charges":[1,-1],"phase_offset":0,"sizes":[8,12,16],"single_charge":2,"single_offset":[.1,-.2],"fit_last_points":2},
 "qwz":{"t":1.3,"m":{"start":-3.2,"stop":3.2,"num":5},"chern_meshes":[11,17],"curvature_mass":.9,"curvature_mesh":15,"strip_mass":.8,"strip_width":6,"strip_k":{"start":-3.1,"stop":3.1,"num":7},"edge_cells":1},
 "haldane":{"t1":1.4,"t2":.2,"phi":.7,"phase_phi":{"start":-3.1,"stop":3.1,"num":15},"phase_mass":{"start":-1.,"stop":1.,"num":15},"mass":{"start":-1.,"stop":1.,"num":9},"check_phis":[.7],"check_masses":[.2],"chern_meshes":[15,21],"phase_data_stride":2},
}


def main():
    cases=discover_cases();by_name={Path(c["directory"]).name:c for c in cases.values()}
    probe=read_json(ROOT/by_name["xy_chain"]["config_source"])
    expanded=expand_ranges(probe,merge(probe,{"sizes":{"start":4,"stop":8,"num":3}}))
    assert expanded["sizes"]==[4,6,8]
    partial_grid=merge(probe,{"gamma":{"num":5,"endpoint":False}})
    override(partial_grid,'gamma.scale="linear"')
    compatible(probe,partial_grid)
    assert np.array_equal(grid(partial_grid["gamma"]),np.linspace(0,1,5,endpoint=False))
    assert set(PATCHES)==set(by_name)
    (ROOT/"test-results").mkdir(exist_ok=True);checks=[]
    with TemporaryDirectory(prefix="parameter_checks_",dir=ROOT/"test-results") as temporary:
        output_root=Path(temporary).resolve()
        assert output_root.is_relative_to((ROOT/"test-results").resolve())
        outputs={};configs={}
        for name,entry in by_name.items():
            default=read_json(ROOT/entry["config_source"]);config=merge(default,PATCHES[name])
            compatible(default,config);entry["validate_config"](config)
            out=Output(output_root/name);metrics=entry["run"](out,config)
            assert metrics and all(np.isfinite(v) for v in metrics.values())
            assert out.figure_files and out.data_files
            configs[name]=config;outputs[name]=(out,metrics)
            print(f"PASS: nondefault {name}",flush=True)
        # Independent physical checks under the newly exposed parameters.
        from simulations.ising_1d import model as ising
        T=np.array([.7,1.4,2.2]);J=1.3;h=.2
        energy,heat,mag,ratio=ising.thermodynamics(T,J,h)
        expected=np.sinh(h/T)/np.sqrt(np.sinh(h/T)**2+np.exp(-4*J/T));close(mag,expected)
        from simulations.xxz import model as xxz
        a=xxz.xxz(4,.5,nup=1,periodic=False,J=1.4,h=.2)[0].toarray()
        b=xxz.xxz(4,.5,nup=1,periodic=False,J=1.4,h=0)[0].toarray()
        close(a-b,.2*np.eye(len(a)))
        from simulations.kitaev import model as kitaev
        from simulations.ssh import model as ssh
        from simulations.xy_chain import model as xy
        close(ssh.ssh(6,.78,1.3,0),ssh.ssh(6,.78,1.3,0.))
        close(kitaev.kitaev(6,0,t=1.3),kitaev.kitaev(6,0.,t=1.3))
        close(xy.xy_bdg(6,.4,h=0),xy.xy_bdg(6,.4,h=0.))
        H=kitaev.kitaev(8,.5,t=1.2,delta=.3,periodic=True)
        swap=np.block([[np.zeros((8,8)),np.eye(8)],[np.eye(8),np.zeros((8,8))]])
        close(swap@H.conj()@swap,-H);close(H,H.T)
        from simulations.ising_2d import model as mc
        integer,_=mc.ising_metropolis(4,200,19,burn=3,sweeps=8,thin=1,J=100,h=0)
        floating,_=mc.ising_metropolis(4,200.,19,burn=3,sweeps=8,thin=1,J=100.,h=0.)
        close(integer,floating)
        from simulations.common.numerics import low_eigensystem
        from scipy.sparse import csr_matrix
        close(low_eigensystem(csr_matrix(np.diag(np.arange(40))),1)[0][0],0,1e-9)
        integer_chain=2*np.eye(40,dtype=int)-np.eye(40,k=1,dtype=int)-np.eye(40,k=-1,dtype=int)
        close(low_eigensystem(csr_matrix(integer_chain),1)[0][0],2-2*np.cos(np.pi/41),1e-9)
        spins=np.random.default_rng(2).choice([-1,1],size=(5,5));old=mc.ising_energy(spins,1.4,.2,False)
        expected=2*spins[0,0]*(1.4*(spins[1,0]+spins[0,1])+.2);spins[0,0]*=-1
        close(mc.ising_energy(spins,1.4,.2,False)-old,expected)
        # Seeded nondefault Monte Carlo must reproduce the raw time series.
        entry=by_name["ising_2d"];repeat=Output(output_root/"mc_repeat");entry["run"](repeat,configs["ising_2d"])
        original=next(p for p in outputs["ising_2d"][0].data_files if "samples" in p)
        duplicate=next(p for p in repeat.data_files if "samples" in p)
        assert (ROOT/original).read_bytes()==(ROOT/duplicate).read_bytes()
        checks.append("nondefault physics and deterministic Monte Carlo")
        # Two-axis CLI sweep, partial config precedence, saved-config replay.
        catalog_hash=hashlib.sha256((ROOT/"simulations/catalog.json").read_bytes()).hexdigest()
        suffix=uuid.uuid4().hex[:10];run_name="20261202_parameter_test_"+suffix
        archive=(ROOT/"simulations/ssh/results"/run_name).resolve()
        replay=(archive.parent/(run_name+"_replay")).resolve()
        partial=output_root/"partial.json";write_json(partial,{"cells":5,"t2":.8,"ratios":[.4,.8],"density_ratios":[.4]})
        command=[sys.executable,"simulations/run.py","--model","ssh","--config",str(partial),
                 "--set","cells=6","--set","t2=1.3","--sweep","staggered=[0,0.25]",
                 "--sweep",'cells={"start":6,"stop":8,"num":2}',"--run-name",run_name]
        try:
            subprocess.run(command,cwd=ROOT,check=True)
            manifest=read_json(archive/"sweep_manifest.json");assert len(manifest["points"])==4
            assert len(manifest["summary_data"])==1 and len(manifest["summary_figures"])==2
            for point in manifest["points"]:
                config=read_json(ROOT/point["effective_config"]);assert config["t2"]==1.3
                assert [config["staggered"],config["cells"]]==point["sweep_values"]
                assert point["metrics"]["min_abs_energy"]>=abs(config["staggered"])-1e-10
            saved=manifest["points"][0]["effective_config"]
            subprocess.run([sys.executable,"simulations/run.py","--model","ssh","--config",saved,"--run-name",replay.name],cwd=ROOT,check=True)
            replay_record=read_json(replay/"run_manifest.json")["case"]
            for first,second in zip(manifest["points"][0]["data"],replay_record["data"]):
                assert (ROOT/first).read_bytes()==(ROOT/second).read_bytes()
            assert hashlib.sha256((ROOT/"simulations/catalog.json").read_bytes()).hexdigest()==catalog_hash
        finally:
            for path in (archive,replay):
                assert path.is_relative_to((ROOT/"simulations/ssh/results").resolve()) and path.name.startswith("20261202_parameter_test_")
                if path.exists():shutil.rmtree(path)
        checks.append("Cartesian sweep, precedence, numeric plots and config replay")
        # Invalid configurations must be rejected before outputs are created.
        invalid=[["--set","unknown=1"],["--set","cells=2.5"],["--set","cells=true"],
                 ["--set","ratios.num=0"],["--set","t2=NaN"],["--set","t2=-1"],
                 ["--set","t2=2","--run-name","20261202_classic_lattice_models"],
                 ["--run-name","../invalid"]]
        for arguments in invalid:
            tail=[] if "--run-name" in arguments else ["--print-config"]
            result=subprocess.run([sys.executable,"simulations/run.py","--model","ssh",*arguments,*tail],cwd=ROOT,capture_output=True)
            assert result.returncode==2,result.stdout
        checks.append("unknown fields, types, ranges and nonfinite values")
    write_json(ROOT/"test-results/parameter-checks.json",{"passed":True,"models":len(cases),"checks":checks})
    print(f"All parameter checks passed for {len(cases)} models.")


if __name__=="__main__":main()
