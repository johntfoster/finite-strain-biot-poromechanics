#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Isolate density elimination from fluid time-discretization at finite strain."""
import argparse
import csv
import json
import re
from pathlib import Path
import subprocess
import numpy as np
from run_provenance import ROOT, digest, observe, complete

BINARY=ROOT/'moose_app/nonlinear_biot_ad-opt'
DECKS=ROOT/'moose_app/test/tests/reviewer_density_comparison'
CASES=dict(A='independent_rate', B='eliminated_rate', C='eliminated_mass')


def load(path):
    with path.open() as stream:
        return [{k:float(v) for k,v in r.items()} for r in csv.DictReader(stream)]


def run(out, case, nx, ny, dt, end):
    name=f'{case}_{nx}x{ny}_{dt:g}'
    directory=out/name
    directory.mkdir(parents=True, exist_ok=True)
    deck=directory/'input.i'
    source=(DECKS/(CASES[case]+'.i')).read_text()
    source=source.replace('mesh_nx := 4', f'mesh_nx := {nx}').replace('mesh_ny := 1',f'mesh_ny := {ny}')
    source=source.replace('dt = 0.01',f'dt = {dt:.16g}').replace('end_time = 0.04',f'end_time = {end:.16g}')
    deck.write_text(source)
    command=[str(BINARY),'-i',str(deck),'--no-color']
    provenance=observe(BINARY,command)
    library=ROOT/'moose_app/lib/libnonlinear_biot_ad-opt.so.0.0.0'
    libhash=digest(library)
    result=subprocess.run(command,cwd=directory,capture_output=True,text=True)
    (directory/'run.log').write_text(result.stdout+result.stderr)
    if result.returncode:
        raise RuntimeError(f'{name}: simulation failed; inspect run.log')
    rows=load(directory/'input_out.csv')
    time=np.array([r['time'] for r in rows])
    if abs(time[-1]-end)>1e-10 or abs(time[0])>1e-12:
        raise AssertionError(f'{name}: missing endpoints')
    if np.max(np.abs(np.diff(time)-dt))>1e-10:
        raise AssertionError(f'{name}: unexpected timestep/cutback')
    if not all(all(np.isfinite(v) for v in r.values()) for r in rows):
        raise AssertionError(f'{name}: nonfinite output')
    if not all(r['J_min']>0 and r['density_min']>0 and 0<r['phi_min']<=r['phi_max']<1 for r in rows):
        raise AssertionError(f'{name}: inadmissible state')
    solid=max(r['solid_material_mass_constraint_l2'] for r in rows)/np.sqrt(.1)
    eos=max(r['solid_mineral_eos_constraint_l2'] for r in rows)/np.sqrt(.1)
    if case!='A' and solid>1e-12:
        raise AssertionError(f'{name}: eliminated solid mass {solid}')
    if eos>1e-9:
        raise AssertionError(f'{name}: EOS residual {eos}')
    mass=np.array([r['water_mass'] for r in rows])
    reaction=np.cumsum(np.r_[0.,np.diff(time)*np.array([r['outflow_reaction'] for r in rows[1:]])])
    darcy=np.cumsum(np.r_[0.,np.diff(time)*np.array([r['outflow'] for r in rows[1:]])])
    defect=mass-mass[0]+reaction
    relative=float(np.max(np.abs(defect))/mass[0])
    if case=='C' and relative>1e-8:
        raise AssertionError(f'{name}: conservative reaction defect {relative}')
    if digest(library)!=libhash:
        raise AssertionError('Application library changed during run')
    provenance=complete(provenance,list(directory.glob('*.csv'))+[deck,directory/'run.log'])
    provenance['application_library_sha256']=libhash
    provenance['source_hashes']={str(p.relative_to(ROOT)):digest(p) for p in sorted((ROOT/'moose_app/src').rglob('*.C'))+sorted((ROOT/'moose_app/include').rglob('*.h'))+[Path(__file__)]}
    (directory/'provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
    for row,qr,qd,df in zip(rows,reaction,darcy,defect):
        row.update(cumulative_reaction=qr,cumulative_darcy=qd,mass_defect=df)
    metrics=dict(case=case,nx=nx,ny=ny,dt=dt,end=end,solid_mass_normalized_l2=solid,
        solid_mass_integral_error=max(abs(r['solid_mass_integral_error']) for r in rows),
        eos_normalized_l2=eos,relative_reaction_mass_defect=relative,
        relative_darcy_mass_defect=float(np.max(np.abs(mass-mass[0]+darcy))/mass[0]),
        max_storage_rate_defect=max(abs(r['water_rate']-r['water_discrete_rate']) for r in rows[1:]),
        final_reaction_discharge=float(reaction[-1]),
        final_darcy_discharge=float(darcy[-1]),
        min_J=min(r['J_min'] for r in rows),max_phi=max(r['phi_max'] for r in rows),
        pressure_x0_peak=max(r['pressure_x0'] for r in rows),
        provenance=str((directory/'provenance.json').relative_to(ROOT)))
    print(json.dumps(metrics),flush=True)
    return metrics,rows


def jacobians(out):
    report={}
    for name in ['independent_rate','eliminated_rate']:
        command=[str(BINARY),'-i',str(DECKS/(name+'_jacobian.i')),
            'Executioner/num_steps=2', f'Outputs/file_base={out/name}',
            '--color','off','-snes_test_jacobian','-snes_force_iteration','true','-snes_test_err','1e-9']
        observed=observe(BINARY,command)
        result=subprocess.run(command,cwd=out,capture_output=True,text=True)
        log=out/(name+'.log');log.write_text(result.stdout+result.stderr)
        pairs=[(float(a),float(b)) for a,b in re.findall(
            r'\|\|J - Jfd\|\|_F/\|\|J\|\|_F\s?=?\s?(\S+), \|\|J - Jfd\|\|_F\s?=?\s?(\S+)',log.read_text())]
        accepted=bool(pairs) and result.returncode==0 and all(a<1e-7 and b<1e-5 for a,b in pairs)
        report[name]=dict(accepted=accepted,comparisons=pairs,returncode=result.returncode,
            provenance=complete(observed,[log]),ratio_tolerance=1e-7,difference_tolerance=1e-5)
    (out/'jacobian-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    if not all(r['accepted'] for r in report.values()):
        raise AssertionError(report)
    print(json.dumps(report,indent=2))


def main():
    global BINARY
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,required=True)
    parser.add_argument('--study',choices=['smoke','main','spatial'],default='smoke')
    parser.add_argument('--curate',action='store_true')
    parser.add_argument('--binary',type=Path,default=BINARY)
    parser.add_argument('--jacobians',action='store_true')
    parser.add_argument('--time-steps',type=float,nargs='+',default=[.004,.002,.001],
                        help='Explicit main-study time steps; every selected run must complete')
    args=parser.parse_args()
    BINARY=args.binary.resolve()
    if any(dt<=0 for dt in args.time_steps):
        parser.error('Time steps must be positive')
    out=args.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
    if args.jacobians:
        return jacobians(out)
    configurations={'smoke':[(4,1,.01,.04)],'main':[(20,2,dt,.7) for dt in args.time_steps],'spatial':[(40,4,.002,.7)]}[args.study]
    metrics,comparisons=[],[]
    for nx,ny,dt,end in configurations:
        histories={}
        for case in CASES:
            metric,history=run(out,case,nx,ny,dt,end)
            metrics.append(metric);histories[case]=history
            (out/'partial.json').write_text(json.dumps(metrics,indent=2)+'\n')
        for left,right in [('A','B'),('B','C')]:
            a,b=histories[left],histories[right]
            differences={key:max(abs(x[key]-y[key]) for x,y in zip(a,b)) for key in ['pressure_x0','pressure_x03','pressure_x08','cumulative_reaction','side_displacement']}
            comparisons.append(dict(pair=f'{left}-{right}',nx=nx,ny=ny,dt=dt,max_absolute_differences=differences))
    report=dict(accepted=True,scope='Controlled finite-deformation discretization demonstration, not physical or analytical Mandel validation',metrics=metrics,comparisons=comparisons)
    (out/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    if args.curate:
        (ROOT/f'validation/reviewer_density_{args.study}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
