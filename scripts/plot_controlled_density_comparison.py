#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Plot verified density/storage comparisons at common loading and sample times."""
import csv
from pathlib import Path
import shutil
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.agent/shared/tools/figures'))
import texfig
texfig.setup()
import matplotlib.pyplot as plt
def read(name):
    with (ROOT/'validation'/name).open() as stream:return list(csv.DictReader(stream))
metrics=read('controlled_density_metrics.csv')
diffs=read('controlled_density_profile_differences.csv')
fig,axes=texfig.figure(width=0.985,aspect=0.42,ncols=2)
for case,color in [('A','#356e9d'),('B','#c57a26'),('C','#3c8b68')]:
    r=sorted([r for r in metrics if r['case']==case and r['nx']=='20'],key=lambda r:float(r['dt']))
    axes[0].loglog([float(x['dt']) for x in r],[float(x['relative_reaction_mass_defect']) for x in r],'-o',label=case,color=color,ms=3)
for pair,color in [('A-B','#356e9d'),('B-C','#c57a26')]:
    r=sorted([r for r in diffs if r['pair']==pair and r['nx']=='20' and float(r['time'])==.2],key=lambda r:float(r['dt']))
    axes[1].loglog([float(x['dt']) for x in r],[float(x['pressure_profile_linf_Pa'])/1e6 for x in r],'-o',label=pair,color=color,ms=3)
axes[0].set(xlabel='Time step (s)',ylabel='Relative reaction mass defect')
axes[1].set(xlabel='Time step (s)',ylabel='Profile difference at 0.2 s (MPa)')
for ax in axes:ax.grid(alpha=.2);ax.legend(frameon=False)
texfig.save(fig,ROOT/'figures/controlled_density_comparison',close=False)
# The website (docs/) shows the same TeX-typeset figure as a PNG.
p=ROOT/'figures/controlled_density_comparison.png';fig.savefig(p,dpi=220);plt.close(fig)
shutil.copyfile(p,ROOT/'docs/assets/img'/p.name)
