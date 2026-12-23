# Controlled density-elimination comparison

Finite-deformation Mandel compression (platen ramp to t = 0.2 s, drainage to
0.7 s) solved three ways on matched discretizations:

- **A** keeps an independent Q2 partial-density field with chain-rule storage;
- **B** eliminates density at the same storage approximation;
- **C** differences complete fluid mass.

Nine runs: A, B and C at dt = 0.004 s and 0.002 s on the 20×2 mesh, and at
dt = 0.002 s on 40×4. The archived figure shows the maximum
relative fluid-mass defect from integrated boundary reactions and the maximum
pressure-profile differences A−B and B−C over 41 common points at t = 0.2 s.
These are differences between discretizations, not errors against the linear
Mandel solution.

- **Manuscript:** `sec:fluid-storage-and-transport` (the comparison itself is archived here and reported in the response to reviewers, not in the paper)
- **Status:** complete (runs of 26 November 2026; MOOSE not rerun for this page)
- **Cost:** 1 core, about 13 min wall for the nine runs; curation and plotting about 10 s

## What is verified against what

For every run the driver checks that the final time is reached without
cutbacks, all outputs are finite, J, density and porosity stay admissible,
eliminated solid mass (B, C) holds to 1e-12 and the mineral EOS residual to
1e-9, and it compares the water-mass change with integrated reactions and
Darcy discharge. Jacobians of the comparison decks are checked separately
(`--jacobians`, `validation/reviewer_density_jacobians.json`). The curation
re-hashes every raw output against its run provenance before sampling.

## Before you start

Build or obtain the application once (see [building the application](setup.html)).
Run every command from the repository root inside the MOOSE environment
(`.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- …`).

## Reproduce

```sh
python3 validation/scripts/check_reviewer_density_comparison.py \
  --output-dir .agent-runtime/density-main --study main --time-steps .004 .002 --curate
python3 validation/scripts/check_reviewer_density_comparison.py \
  --output-dir .agent-runtime/density-spatial --study spatial --curate
python3 validation/scripts/summarize_controlled_comparison.py \
  --main .agent-runtime/density-main --spatial .agent-runtime/density-spatial
python3 scripts/plot_controlled_density_comparison.py
```

Each run directory `<case>_<nx>x<ny>_<dt>/` holds the generated `input.i`
(the tracked template with mesh, `dt` and `end_time` substituted),
`input_out.csv`, the pressure-line samples, `run.log` and `provenance.json`.
`--curate` writes `validation/reviewer_density_{main,spatial}.json`; the
summary writes `validation/controlled_density_{profiles,profile_differences,metrics}.csv`
and `validation/controlled_density_profile_verification.json`. The plot script
writes `figures/controlled_density_comparison.{pgf,pdf,png}` and
`docs/assets/img/controlled_density_comparison.png`.

Without `--time-steps` the main study also attempts dt = 0.001 s; with the
recorded strict tolerances A and C stop before 0.7 s (see
`validation/reviewer_density_fine_attempts.json`), so the published figure uses
the two complete levels only.

## What was rerun on 14 December 2026

- `summarize_controlled_comparison.py`, in a scratch copy of the repository,
  from the raw run directories of the published runs
  (`.agent-runtime/jmps-revision-2026-11-25/wp3/density-{main,spatial}/`): all
  four curated files are byte-identical, and every raw output matched its
  recorded hash.
- The plot script, in a scratch copy: the PGF is byte-identical to `figures/`.
- Deck generation only: the current driver regenerates the B and C decks byte
  for byte; A differs only in the header comment of `independent_rate.i`,
  edited after the runs.
- MOOSE was **not** rerun.

## Code revision used for the published result

Application library sha256 `fd7f006b…` (25 November 2026 build; sources
committed in `b3d60d5`), the same library as the current local build;
launcher copy under `.agent-runtime/jmps-revision-2026-11-25/wp3/runtime/bin/`
with the relocated-framework paths described in
`validation/controlled_comparison_notes.md`. MOOSE framework `abafb58b`.

## Known gaps

- MOOSE has not been rerun for this page.
- The driver gained `--time-steps` after the runs; the launch-time driver is a
  reconstruction kept in the private run tree
  (`validation/controlled_density_execution_provenance.json`, driver-provenance
  correction).
- A three-level time refinement is not available (dt = 0.001 s failed for A and C).
