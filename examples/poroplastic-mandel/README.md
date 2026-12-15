# Coupled poroplastic compression and drainage

The Mandel geometry and water law with the implicit poroplastic material
(c0 = 20 MPa, H = 100 MPa): a platen compression ramp to t = 0.2 s, then a
hold to 0.7 s. `fig:poroplastic-mandel-biot-ratio` shows B/B0 at six times on
the scale of `fig:mandel-normalized-biot-contours`, with the elements whose
plastic increment exceeds 1e-9 outlined; `fig:poroplastic-mandel-history`
shows pressure at X = 0 and 0.8 m and the averages of B and of the virgin
B_el(p, J).

- **Manuscript:** `sec:coupled-poroplastic-mandel`;
  `fig:poroplastic-mandel-biot-ratio`, `fig:poroplastic-mandel-history`
- **Status:** complete (MOOSE results from 24 September 2026; not rerun for this page)
- **Cost:** 1 core, about 45 min wall of MOOSE runs (the 40×4, dt = 0.0025 s
  run about 30 min); plotting about 12 s

## What is verified against what

`validation/scripts/check_poroplastic_mandel.py` runs and checks:

| Run | Overrides on `compression.i` | Purpose |
| --- | --- | --- |
| `storage` | `+ storage_samples.i`, 4×1, step 0.01, to 0.24 s | discrete storage against the chain rule |
| `jacobian` | 2×2, step 0.02, `stiffness_scale_pa=1 cohesion_pa=.02`, `-snes_test_jacobian` | AD Jacobian |
| `temporal_coarse`, `fine`, `temporal_fine` | 20×2, step 0.01 / 0.005 / 0.0025 | temporal sensitivity |
| `spatial_coarse`, `spatial_fine` | 10×1 step 0.005; 40×4 step 0.0025 | spatial sensitivity; `spatial_fine` is plotted |
| `elastic_limit` | 4×1, `cohesion_pa=1e12`, to 0.24 s | reduces to the elastic deck |
| `elastic_reference` | `large.i` from `reproduce_mandel_publication.prepare_decks()`, 4×1 | elastic reference for the limit |

It checks fluid mass against boundary reactions, solid mass and the mineral
EOS, the elastic limit and the refinement differences, and records
source hashes and execution provenance in
`validation/poroplastic_mandel_verification.json`.

## Before you start

Build or obtain the application once (see [building the application](setup.html)).
Run every command from the repository root.

## Reproduce

```sh
make plastic-flow   # = moose_conda_env.sh run -- python3 validation/scripts/check_poroplastic_mandel.py --curate
python3 scripts/plot_poroplastic_mandel.py
```

Raw output goes to `.agent-runtime/poroplastic-mandel/`; `--curate` writes
`validation/poroplastic_mandel_{history,contours}.csv` and
`validation/poroplastic_mandel_verification.json`. The plot script writes
`figures/poroplastic_mandel_{biot_ratio,history}.{pgf,pdf,png}` and PNG copies in
`docs/assets/img/`; it imports the contour plotting and colour limits from
`scripts/plot_mandel_extended_results.py`.

## What was rerun on 14 December 2026

- The plot script, in a scratch copy, from the committed CSVs: both PGF files
  are byte-identical to `figures/`.
- The 19 source files hashed in the verification record (decks, materials,
  kernels, driver) match the current tree; the 9 raw run CSVs in
  `.agent-runtime/poroplastic-mandel/` match their recorded hashes.
- Deck generation only: the current `prepare_decks()` writes `large.i`
  byte-identical to the deck used for `elastic_reference` (copy in `inputs/`).
- MOOSE was **not** rerun.

## Code revision used for the published result

`moose_app/nonlinear_biot_ad-opt` (sha256 `43985895…`), built from commit
`9e469c8` (24 September 2026), MOOSE framework `abafb58b`. All hashed sources
are unchanged in the current `moose_app/`.

## Known gaps

- MOOSE has not been rerun with the current build.
- The curation from raw output happens inside the driver (no `--curate-existing`
  path), so it was not repeated here; the Exodus files exceed 5 MB and are not
  copied.
