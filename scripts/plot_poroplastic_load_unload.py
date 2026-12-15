#!/usr/bin/env python3
"""Plot the V3 load-unload branch coefficients.

Reads validation/poroplastic_load_unload.csv (curated by
validation/scripts/check_poroplastic_load_unload.py) and writes
figures/poroplastic_load_unload.png and .pgf.

After monotonic plastic (dilative) loading to a peak compression the plastic
pore allocation a^p is frozen, so the coefficient on the unloading branch is
the fixed-history, fixed-pressure tangent (the unload/reload reading of alpha
in the literature).  The figure shows the virgin elastic coefficient B_el
(dashed), the monotonic-loading coefficient (solid, a^p = a^p(compression)),
and the unload-branch coefficient (markers, a^p frozen at the peak): the
unload coefficient lies above both the elastic and the monotonic-loading
values at the same compression.
"""

import csv
import os

import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, ".agent/shared/tools/figures"))
import texfig

texfig.setup()
import matplotlib.pyplot as plt
csv_path = os.path.join(ROOT, "validation", "poroplastic_load_unload.csv")

mono = []
unload = []
with open(csv_path, newline="") as fh:
    for r in csv.DictReader(fh):
        branch = r["branch"]
        row = {"branch": branch}
        for k, v in r.items():
            if k != "branch":
                row[k] = float(v)
        (mono if row["branch"] == "monotonic" else unload).append(row)
mono.sort(key=lambda r: r["compression"])
unload.sort(key=lambda r: r["compression"])

fig, ax = texfig.figure(width=0.708, aspect=0.696)
x_el = [r["compression"] for r in mono]
ax.plot(x_el, [r["B_el"] for r in mono], "--", color="tab:gray", lw=1.6,
        label=r"$B_{\mathrm{el}}$ (virgin elastic)")
ax.plot(x_el, [r["B"] for r in mono], "-", color="tab:blue", lw=1.8,
        label="monotonic loading")
ax.plot([r["compression"] for r in unload], [r["B"] for r in unload],
        "-o", color="tab:red", lw=1.5, ms=4,
        label=r"unload branch ($a^p$ frozen at peak)")
ax.set_xlabel("Axial compression  $1-\\lambda_a$")
ax.set_ylabel("Biot coefficient  $B$")
ax.set_title("Unload-loop coefficient (frozen plastic history)")
ax.grid(alpha=0.3)
ax.legend(loc="lower left", framealpha=0.9)

# The website (docs/) shows the same TeX-typeset figure as a PNG.
png_path = os.path.join(ROOT, "figures", "poroplastic_load_unload.png")
fig.savefig(png_path, dpi=200)
print("wrote", png_path)

pgf_path, pdf_path = texfig.save(fig, os.path.join(ROOT, "figures", "poroplastic_load_unload"))
print("wrote", pgf_path)
print("wrote", pdf_path)

# Publish the same image used by the repository figure set.
import shutil
shutil.copyfile(png_path, os.path.join(ROOT, "docs/assets/img", os.path.basename(png_path)))
