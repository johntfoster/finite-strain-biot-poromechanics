#!/usr/bin/env python3
"""Plot the poroplastic Delta-B vs compression curve (single-element, drained,
prescribed uniaxial-strain compression; ideal Drucker-Prager, M=0.6, beta=0.4).

Reads validation/poroplastic_delta_b.csv and writes figures/poroplastic_delta_b.png.
"""
import csv
import os

import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, ".agent/shared/tools/figures"))
import texfig

texfig.setup()
import matplotlib.pyplot as plt
csv_path = os.path.join(ROOT, "validation", "poroplastic_delta_b.csv")
png_path = os.path.join(ROOT, "figures", "poroplastic_delta_b.png")

rows = []
with open(csv_path, newline="") as fh:
    for r in csv.DictReader(fh):
        v = {k: float(val) for k, val in r.items()}
        rows.append(v)

comp = [r["compression"] for r in rows]
b_el = [r["B_el"] for r in rows]
b_pl = [r["B_pl"] for r in rows]
db = [r["delta_B"] for r in rows]

fig, (ax1, ax2) = texfig.figure(width=0.985, aspect=0.469, ncols=2)
ax1.plot(comp, b_el, "-o", color="tab:gray", label=r"$B_{\mathrm{el}}$ (elastic)")
ax1.plot(comp, b_pl, "-s", color="tab:red", label=r"$B_{\mathrm{pl}}$ (poroplastic)")
ax1.axhline(0.6, color="black", lw=0.8, ls=":", label=r"$B_0$ (small-strain limit)")
ax1.set_xlabel("Axial compression  $1-\\lambda_a$")
ax1.set_ylabel("Biot coefficient  $B$")
ax1.set_title("Biot coefficient under compression")
ax1.legend()
ax1.grid(alpha=0.3)

ax2.plot(comp, db, "-^", color="tab:blue")
ax2.set_xlabel("Axial compression  $1-\\lambda_a$")
ax2.set_ylabel(r"$\Delta B = B_{\mathrm{pl}} - B_{\mathrm{el}}$")
ax2.set_title("Plastic history contribution to $B$")
ax2.grid(alpha=0.3)

# The website (docs/) shows the same TeX-typeset figure as a PNG.
fig.savefig(png_path, dpi=200)
print("wrote", png_path)

pgf_path, pdf_path = texfig.save(fig, os.path.join(ROOT, "figures", "poroplastic_delta_b"))
print("wrote", pgf_path)
print("wrote", pdf_path)

# Publish the same image used by the repository figure set.
import shutil
shutil.copyfile(png_path, os.path.join(ROOT, "docs/assets/img", os.path.basename(png_path)))
