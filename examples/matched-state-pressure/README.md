# Pressure probes at a frozen plastic state

One MOOSE material-point history at the publication parameters (c0 = 20 MPa,
H = 100 MPa) supplies three stored states: virgin, loaded (post-yield, t = 1) and
unloaded (t = 2). At each state the deformation, plastic factor and hardening
are frozen and 51 pressures from 0 to 1 GPa are applied. The tensile-positive
mean Mandel stress increment and the yield-function increment (both plotted in
the manuscript figure) and the extra yield shift from the modified stress
transformation (recorded in the CSV, not plotted) are evaluated by independent
energy derivatives in Python. These are trial-state post-processing probes, not
new return-mapped MOOSE paths.

- **Manuscript:** `sec:plastic-loading-incremental-rate` (pressure shift of the trial yield function; the probes and figure are archived here, not in the paper)
- **Status:** complete (run on 26 November 2026; MOOSE not rerun for this page)
- **Cost:** 1 core; one MOOSE material-point run (seconds) plus 153 probes; plotting about 5 s

## What is verified against what

For each probe the driver compares the energy-derived Kirchhoff stress with the
closed form, the mean increment with K p Jbar / K_s, the yield increment with
M K p Jbar / K_s, the deviatoric increment with zero and the artificial shift
with M (B − B_el) p J; all errors normalized by G must stay below 2e-7 (the
record shows the largest). It also checks that the application library did not
change during the run.

## Before you start

Build or obtain the application once (see [building the application](setup.html)).
Run every command from the repository root.

## Reproduce

```sh
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- \
  python3 validation/scripts/check_matched_state_pressure.py \
  --output-dir .agent-runtime/matched-state --curate
python3 scripts/plot_matched_state_pressure.py
```

The driver writes `history.i`, its log, `pressure.csv` and `verification.json`
under `--output-dir`, then (with `--curate`) `validation/matched_state_pressure.csv`
and `validation/matched_state_pressure_verification.json`.
`--binary` selects another launcher; the recorded run used a byte-identical
launcher under `.agent-runtime/jmps-revision-2026-11-25/wp3/runtime/bin/`
because the prebuilt framework had been relocated (see
`validation/controlled_comparison_notes.md`).

Outputs of the plot script: `figures/matched_state_pressure.{pgf,pdf,png}` and
`docs/assets/img/matched_state_pressure.png`.

## What was rerun on 14 December 2026

- The plot script, in a scratch copy, from the committed CSV: the PGF is
  byte-identical to `figures/matched_state_pressure.pgf`.
- Deck generation only: the current driver writes `history.i` byte-identical to
  the recorded deck (copy in `inputs/`).
- The SHA-256 of the raw `pressure.csv` in the run tree equals
  `validation/matched_state_pressure.csv` and the recorded `data_sha256`.
- MOOSE was **not** rerun.

## Code revision used for the published result

Application library sha256 `fd7f006b…` (25 November 2026), built from the
sources committed in `b3d60d5`; the record names source commit `04b9ef6` plus
the then-uncommitted changes. This is the same library as the current local
build in `moose_app/lib/`. MOOSE framework `abafb58b`.

## Known gaps

- MOOSE has not been rerun for this page.
