#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Plot verified common-state pressure increments for manuscript and website."""
import csv
import json
from pathlib import Path
import shutil
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'pgf.texsystem':'lualatex','pgf.rcfonts':False,
    'font.family':'serif','font.size':9,'legend.fontsize':8})
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pgf import FigureCanvasPgf
ROOT=Path(__file__).resolve().parents[1]
record=json.loads((ROOT/'validation/matched_state_pressure_verification.json').read_text())
if not record['accepted']:
    raise ValueError('Verified frozen-state data required')
with (ROOT/'validation/matched_state_pressure.csv').open() as stream:
    rows=list(csv.DictReader(stream))
fig,axes=plt.subplots(1,2,figsize=(6.4,2.7))
for name,label,color in [('virgin','virgin','#356e9d'),('post_yield','post-yield','#c57a26'),('unloaded','unloaded','#3c8b68')]:
    selected=[r for r in rows if r['state']==name]
    p=[float(r['pressure'])/1e6 for r in selected]
    axes[0].plot(p,[float(r['mean_increment'])/1e6 for r in selected],label=label,color=color)
    axes[1].plot(p,[float(r['yield_increment'])/1e6 for r in selected],label=label,color=color)
    axes[1].plot(p,[float(r['artificial_yield_shift'])/1e6 for r in selected],color=color,linestyle='--')
axes[0].set(xlabel='Pore pressure (MPa)',ylabel='Mean Mandel increment (MPa)')
axes[1].set(xlabel='Pore pressure (MPa)',ylabel='Yield-function increment (MPa)')
axes[0].legend(frameon=False)
for ax in axes:ax.grid(alpha=.2)
fig.tight_layout()
path=ROOT/'figures/matched_state_pressure.png'
fig.savefig(path,dpi=220)
FigureCanvasPgf(fig).print_pgf(ROOT/'figures/matched_state_pressure.pgf')
shutil.copyfile(path,ROOT/'docs/assets/img'/path.name)
