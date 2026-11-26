#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Audit saved controlled comparisons and curate common-time spatial profiles."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from run_provenance import ROOT,digest
from check_reviewer_density_comparison import load
from check_implicit_poroplastic import write_csv


def profile(directory,step):
    path=directory/f'input_out_pressure_line_{step:04d}.csv'
    rows=load(path)
    return np.array([r['x'] for r in rows]),np.array([r['p'] for r in rows]),path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--main',type=Path,required=True)
    parser.add_argument('--spatial',type=Path,required=True)
    args=parser.parse_args()
    records=[json.loads((p/'verification.json').read_text()) for p in [args.main,args.spatial]]
    if not all(r['accepted'] for r in records):raise AssertionError('Incomplete studies')
    profiles=[];comparison=[];metrics=[];hashes={}
    for directory,record in zip([args.main,args.spatial],records):
        metrics.extend(record['metrics'])
        for m in record['metrics']:
            run=(ROOT/m['provenance']).parent
            provenance=json.loads((run/'provenance.json').read_text())
            for path,expected in provenance['outputs'].items():
                if digest(ROOT/path)!=expected:raise AssertionError(f'Output changed: {path}')
            for time in [.2,.4,.7]:
                x,p,path=profile(run,round(time/m['dt']))
                hashes[str(path.relative_to(ROOT))]=digest(path)
                for xi,pi in zip(x,p):
                    profiles.append(dict(case=m['case'],nx=m['nx'],ny=m['ny'],dt=m['dt'],time=time,x=xi,p=pi))
        configs=sorted(set((m['nx'],m['ny'],m['dt']) for m in record['metrics']))
        for nx,ny,dt in configs:
            for left,right in [('A','B'),('B','C')]:
                for time in [.2,.4,.7]:
                    paths={m['case']:(ROOT/m['provenance']).parent for m in record['metrics'] if (m['nx'],m['ny'],m['dt'])==(nx,ny,dt)}
                    x,a,_=profile(paths[left],round(time/dt))
                    y,b,_=profile(paths[right],round(time/dt))
                    if not np.array_equal(x,y):raise AssertionError('Mismatched sample points')
                    comparison.append(dict(pair=left+'-'+right,nx=nx,ny=ny,dt=dt,time=time,
                        pressure_profile_linf_Pa=float(np.max(abs(a-b))),
                        pressure_profile_rms_Pa=float(np.sqrt(np.mean((a-b)**2)))))
    write_csv(ROOT/'validation/controlled_density_profiles.csv',profiles)
    write_csv(ROOT/'validation/controlled_density_profile_differences.csv',comparison)
    write_csv(ROOT/'validation/controlled_density_metrics.csv',metrics)
    report=dict(accepted=True,scope='Common-time spatial samples from verified finite-deformation comparisons',
        times=[.2,.4,.7],samples_per_profile=41,input_hashes=hashes,
        curated_hashes={str(p.relative_to(ROOT)):digest(p) for p in [ROOT/'validation/controlled_density_profiles.csv',ROOT/'validation/controlled_density_profile_differences.csv',ROOT/'validation/controlled_density_metrics.csv']})
    (ROOT/'validation/controlled_density_profile_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(comparison,indent=2))
if __name__=='__main__':main()
