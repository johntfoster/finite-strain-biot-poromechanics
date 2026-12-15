# Implicit poroplastic material point

Single-element drained material-point paths with the implicit stateful
Drucker–Prager return map (cohesion c0 = 20 MPa, isotropic hardening
H = 100 MPa, M = 0.6, beta = 0.4, K = 1 GPa, G = 0.75 GPa, K_s = 2.5 GPa,
phi_s0 = 0.8). Two figures come from one driver run:

- `fig:implicit-poroplastic-history`: drained loading, unloading and reloading;
  B against axial compression next to the virgin elastic B at the same total
  deformation, and the accumulated plastic distention a^p.
- `fig:implicit-poroplastic-feedback` (appendix): simultaneous compression to
  F_yy = 0.65 and pore-pressure loading to six final pressures, with the
  consistent stress transformation and with the virgin B substituted only in
  that transformation.

- **Manuscript:** `sec:poroplastic-demonstration`, stress-transformation appendix
- **Status:** complete (MOOSE results from 24 September 2026; not rerun for this page)
- **Cost:** 1 core, about 2 min of MOOSE material-point runs; plotting about 10 s

## What is verified against what

`validation/scripts/check_implicit_poroplastic.py` runs MOOSE and then checks
every output row independently in Python: it re-solves the mineral equation,
recomputes the closed-form Biot coefficient at the stored plastic state, checks
return-map consistency and the frozen plastic state during elastic unloading,
objectivity under a rotated deformation, a non-axisymmetric path, and time-step
refinement (dt = 0.02, 0.01, 0.005). Only when every gate passes does `--curate`
write the curated files that the plot script reads. The plot script refuses to
draw unless `validation/implicit_poroplastic_verification.json` is accepted and
uses H = 100 MPa.

## Before you start

Build or obtain the application once (see [building the application](setup.html)).
Run every command from the repository root.

## Reproduce

Full chain (MOOSE, checks, curation, figures):

```sh
make plastic   # = moose_conda_env.sh run -- python3 validation/scripts/check_implicit_poroplastic.py --publication --curate
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- python3 scripts/plot_implicit_poroplastic.py
```

The driver writes its generated decks, logs and per-run provenance under
`.agent-runtime/implicit_poroplastic/` (override with `--output-dir`), then
`validation/implicit_poroplastic_{history,feedback}.csv` and
`validation/implicit_poroplastic_verification.json`. Each deck is
`moose_app/test/tests/implicit_poroplastic/material_path.i` with text
substitutions made by `run()`; copies of three of them are in `inputs/`.

Figures only, from the curated evidence:

```sh
python3 scripts/plot_implicit_poroplastic.py
```

Outputs: `figures/implicit_poroplastic_history.{pgf,pdf,png}`,
`figures/implicit_poroplastic_feedback.{pgf,pdf,png}`, and PNG copies in
`docs/assets/img/`. Needs Matplotlib and LuaLaTeX (the PGF is typeset by
`.agent/shared/tools/figures/texfig.py`).

## What was rerun on 14 December 2026

- The plot script, in a scratch copy of the repository, from the committed
  curated CSVs: both PGF files are byte-identical to `figures/`.
- Deck generation only: the current `check_implicit_poroplastic.run()` writes
  `history.i`, `pressure_1e+09.i` and `reference_1e+09.i` byte-identical to the
  decks of the recorded run.
- All 46 output hashes in the verification record match the raw files still in
  `.agent-runtime/implicit_poroplastic/`.
- MOOSE was **not** rerun.

## Code revision used for the published result

`moose_app/nonlinear_biot_ad-opt` (sha256 `43985895…`), built from commit
`9e469c8` (24 September 2026), MOOSE framework `abafb58b`, conda
`moose-dev 2026.02.20`. The curated CSVs were first committed in `301ec7c` and
`e62234c` and regenerated unchanged by the 24 September run. The current
`moose_app/` differs from that tree only by added diagnostic objects for the
controlled density comparison (commit `b3d60d5`); the material-point objects
are unchanged.

## Known gaps

- MOOSE has not been rerun with the current build to confirm byte-identical
  CSVs.
- The plot scripts are being converted to `texfig`; this page lists them as
  they are.
