#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Verify pressure effects at identical frozen deformation and plastic states.

The MOOSE history generates the stored states. Pressure probes are independent
energy post-processing, not return-mapped MOOSE loading paths.
"""
import argparse
import json
from pathlib import Path
import subprocess
import numpy as np
import check_implicit_poroplastic as constitutive
from check_implicit_poroplastic import (ROOT, BINARY, G, K, KS, PHI0, M,
    run, check, tensor, mineral_volume, energy_stress, write_csv)
from run_provenance import digest


def coefficient(Je, J, p):
    z = mineral_volume(Je, p)
    return 1 - K*z/(KS*J*(1+(1-K/(PHI0*KS))*p*z/KS))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--curate', action='store_true')
    parser.add_argument('--binary', type=Path, default=BINARY)
    args = parser.parse_args()
    constitutive.BINARY = args.binary.resolve()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    library = ROOT/'moose_app/lib/libnonlinear_biot_ad-opt.so.0.0.0'
    before = digest(library)
    history = run(out, 'history', cohesion=2e7, hardening=1e8)
    history_checks = check(history, cohesion=2e7, hardening=1e8)
    samples = [('virgin', np.eye(3), np.eye(3), 0., 0.)]
    for name, time in [('post_yield', 1.), ('unloaded', 2.)]:
        row = next(r for r in history if abs(r['time']-time)<1e-8)
        samples.append((name, np.diag([1., row['compression'], 1.]),
                        tensor(row, 'fp'), row['accumulated_avg'], time))
    rows, states = [], []
    worst = dict(energy_stress=0., mean_increment=0., q_increment=0.,
                 yield_increment=0., artificial_yield_shift=0.)
    for name, F, Fp, gamma, time in samples:
        Fe = F@np.linalg.inv(Fp)
        J, Je = np.linalg.det(F), np.linalg.det(Fe)
        states.append(dict(name=name, time=time, F=F.tolist(), Fp=Fp.tolist(),
                           gamma=gamma, J=J, Je=Je, ap=np.linalg.det(Fp)))
        base = None
        for p in np.linspace(0, 1e9, 51):
            z = mineral_volume(Je, p)
            phi = PHI0*z/J
            if not (0<phi<1):
                raise AssertionError(f'{name}: inadmissible fraction {phi} at {p}')
            shape = Fe@Fe.T
            exact = (G*Je**(-2/3)*(shape-np.trace(shape)/3*np.eye(3))
                     +(K*np.log(Je)+K*p*z/KS)*np.eye(3))
            tau = energy_stress(Fe,p)
            mandel = Fe.T@tau@np.linalg.inv(Fe.T)
            mean = -np.trace(mandel)/3
            dev = mandel+mean*np.eye(3)
            q = np.sqrt(1.5*np.sum(dev*dev))
            f = q-M*mean-2e7-1e8*gamma
            B, Bel = coefficient(Je,J,p), coefficient(J,J,p)
            shift = (B-Bel)*p*J
            modified = mandel+shift*np.eye(3)
            modified_mean = -np.trace(modified)/3
            modified_q = np.sqrt(1.5*np.sum((modified+modified_mean*np.eye(3))**2))
            modified_f = modified_q-M*modified_mean-2e7-1e8*gamma
            if base is None:
                base = (mean,q,f)
            errors = dict(energy_stress=np.max(np.abs(tau-exact))/G,
                mean_increment=abs(-(mean-base[0])-K*p*z/KS)/G,
                q_increment=abs(q-base[1])/G,
                yield_increment=abs(f-base[2]-M*K*p*z/KS)/G,
                artificial_yield_shift=abs(modified_f-f-M*shift)/G)
            for key,value in errors.items():
                worst[key] = max(worst[key],float(value))
            rows.append(dict(state=name, pressure=p, mean_increment=-(mean-base[0]),
                yield_increment=f-base[2], q_increment=q-base[1],
                artificial_yield_shift=modified_f-f, B=B, B_el=Bel,
                phi_s=phi, mineral_volume=z, yield_function=f))
    if max(worst.values())>2e-7:
        raise AssertionError(worst)
    if digest(library)!=before:
        raise AssertionError('Application library changed during history run')
    report = dict(accepted=True, scope='Frozen-state independent energy derivatives; no return mapping in pressure sweeps',
        parameters=dict(G=G,K=K,Ks=KS,phi_s0=PHI0,M=M,beta=.4,c0=2e7,H=1e8),
        states=states, pressure_range_Pa=[0,1e9], pressure_points=51,
        errors_normalized_by_G=worst, tolerance=2e-7, history_checks=history_checks,
        source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        application_library_sha256=before,
        source_hashes={str(p.relative_to(ROOT)):digest(p) for p in [Path(__file__),ROOT/'validation/scripts/check_implicit_poroplastic.py']},
        history_provenance=json.loads((out/'history.run.json').read_text()))
    write_csv(out/'pressure.csv',rows)
    report['data_sha256']=digest(out/'pressure.csv')
    (out/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    if args.curate:
        write_csv(ROOT/'validation/matched_state_pressure.csv',rows)
        (ROOT/'validation/matched_state_pressure_verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(accepted=True, errors=worst,states=states),indent=2))

if __name__=='__main__':
    main()
