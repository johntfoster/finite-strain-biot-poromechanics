# Elastic Mandel benchmark and finite-deformation continuation

Plane-strain Mandel consolidation on the quarter domain (1 m × 0.1 m), Q2
displacement and continuous Q1 pore pressure on the solid reference
configuration, barotropic water and exactly eliminated solid density. The
small-load case (P0 = 100 kPa) is compared with the analytical series of
Cheng and Detournay; the same deck with a platen ramp to 1% compression
(t = 0.2 s, then hold to 0.702 s) gives the finite-deformation continuation.

- **Manuscript:** `sec:mandel-verification`; `tab:mandel-parameters`,
  `fig:mandel-pressure-profiles`, `fig:mandel-displacements`,
  `fig:mandel-finite-deformation`, `fig:mandel-normalized-biot-contours`
- **Status:** complete (MOOSE results from 24 September 2026; not rerun for this page)
- **Cost:** 1 core, about 36 min wall: the benchmark refinement study about
  24 min and the four publication runs about 11 min; curation and plotting
  under a minute

## What is verified against what

- `tab:mandel-parameters`: the values are the header parameters of
  `moose_app/test/tests/mandel_implicit_biot/mandel_water_q2_q1.i`
  (K = 1.0, G = 0.75, K_s = 2.5, K_f = 8.0 GPa via `stiffness_scale_pa = 1e9`;
  solid fraction 0.9, so phi_f0 = 0.1; permeability 1.5e-12 m²; viscosity
  1e-3 Pa s; `load_pa = 1e5`). Checked by reading the deck on 14 December
  2026; `compression.i` uses the same values. B0 = 1 − K/K_s = 0.6.
- Small-load profiles: the finite-element pressure and horizontal displacement
  against the analytical series (12 roots; 12 versus 128 roots differ by
  4.4e-7 in normalized pressure). Largest plotted pressure-profile error
  0.0098 of the pressure scale; horizontal displacement 6.8e-4. The vertical
  displacement is prescribed, so its profile checks the boundary condition
  only. Spatial and temporal refinement differences are recorded in
  `validation/mandel_implicit_biot.yml`.
- Finite-deformation run: pointwise solid mass, the mineral equation and the
  closed-form Biot identity hold to 1e-12 or better at every step (the curation
  stops otherwise); spatial (20×2 vs 40×4) and temporal (dt 0.004 vs 0.002 s)
  sensitivity of pressure and average B are recorded in the same file.

## Before you start

Build or obtain the application once (see [building the application](setup.html)).
Run every command from the repository root.

## Reproduce

Full chain (benchmark, four publication runs, curation, figures):

```sh
make mandel   # runs make test first, then:
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- \
  python3 scripts/reproduce_mandel_publication.py --verify-benchmark --curate
python3 scripts/plot_mandel_extended_results.py
```

`reproduce_mandel_publication.py` creates
`.agent-runtime/mandel-publication/<UTC time>/`, runs
`validation/scripts/check_mandel_implicit_biot.py` there (`benchmark/`), writes
`report.i` and `large.i` from the tracked deck, and runs:

| Run | Deck | Mesh | Time steps |
| --- | --- | --- | --- |
| `report` | `report.i` | 40×4 | 0.001 s growing to 0.016 s, to 0.702 s |
| `large_spatial_coarse` | `large.i` | 20×2 | 0.002 s |
| `large_temporal_coarse` | `large.i` | 40×4 | 0.004 s |
| `large_fine` | `large.i` (Exodus output) | 40×4 | 0.002 s |

The exact command lines of the published run are in
`inputs/mandel-publication/20260924T180801007013Z/publication_commands.json`.
`--curate` then runs

```sh
python3 scripts/curate_mandel_profiles.py <run>/report --large-source <run>/large_fine.csv
python3 scripts/extract_mandel_density_contours.py --exodus <run>/large_fine.e
```

which write `validation/mandel_{pressure_profiles,displacement_profiles,large_deformation,density_contours,biot_contours}.csv`,
and updates `validation/mandel_implicit_biot.yml` and
`validation/mandel_execution_provenance.json`. `--curate-existing
--artifacts-dir <run>` repeats only the curation.

Figures only: `python3 scripts/plot_mandel_extended_results.py` writes
`figures/mandel_{pressure_profiles,displacements,finite_deformation,normalized_biot_contours}.{pgf,pdf,png}`
and PNG copies in `docs/assets/img/`.

## What was rerun on 14 December 2026

- Curation from the raw outputs of the published run that remain in
  `.agent-runtime/mandel-publication/20260924T180801007013Z/`:
  `curate_mandel_profiles.py` and `extract_mandel_density_contours.py`, writing
  to a scratch directory, reproduce all five curated CSVs byte for byte.
- The plot script, in a scratch copy, from the committed CSVs: all four PGF
  files are byte-identical to `figures/`.
- Deck generation only: the current `prepare_decks()` writes `report.i` and
  `large.i` byte-identical to the published decks (copies in `inputs/`).
- MOOSE was **not** rerun.

## Code revision used for the published result

`moose_app/nonlinear_biot_ad-opt` (sha256 `43985895…`), built from commit
`9e469c8` (24 September 2026), MOOSE framework `abafb58b`, conda
`moose-dev 2026.02.20`, Python 3.14 with the packages listed in
`validation/provenance.yml`. The current `moose_app/` adds only the diagnostic
objects of the controlled density comparison (commit `b3d60d5`).

## Known gaps

- MOOSE has not been rerun with the current build.
- `large_fine.e` (7.7 MB) exceeds the 5 MB limit for copies here, so the
  contour extraction cannot be repeated from a clean clone without the MOOSE run.
- `curate_mandel_profiles.py` prints its output paths relative to the
  repository root and fails after writing if given paths outside the repository.
