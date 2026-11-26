# Controlled density and frozen-state pressure comparisons

These are implementation and finite-deformation demonstrations with synthetic
parameters, not physical validation or error estimates against linear Mandel.
The production constitutive equations and complete-mass fluid update are unchanged.

## Density and fluid storage

`moose_app/test/tests/reviewer_density_comparison/` retains three cases:
A is the independent Q2 solid partial-density ratio with archived chain-rule
solid and fluid rates; B eliminates density as `1/J` while retaining the same
fluid chain-rule rate; C changes only that fluid rate to the backward difference
of complete reference fluid mass. All use Q2 displacement, Q1 pressure, the same
mineral law, water EOS, Darcy law, geometry and compression boundary history.
A uses the archived solid scaling K; all fluid residuals have scaling `1/rho_f0`.
Reaction discharge is converted back to physical mass rate before integration.

The comparison material publishes the archived independent variable and its
backward-Euler rate as properties consumed by the unchanged local mineral
material. The archived material differs only in that variable/property access.
The new kernels reproduce the archived test-times-storage and negative
reference-flux-gradient residuals. No framework or shared production file changes
are needed. These objects have only comparison-deck consumers.

The nonlinear Jacobian test uses a dimensionless equivalent (stress unit 1 GPa,
density unit 1000 kg/m3) so the finite-difference perturbation does not perturb
displacement on the scale of the pressure unknown. Length and time units remain
one metre and one second. The physical runs retain their dimensional parameters;
Jacobian relative and absolute tolerances remain `1e-7` and `1e-5`.
The default forward-difference perturbation gave a relative discrepancy up to
`1.12e-7`; refining the PETSc differencing parameter to `1e-9` reduced the
maxima to `6.85e-9` (A) and `7.74e-9` (B). Absolute discrepancies were below
`4.85e-7`. This is a finite-difference resolution check, not a relaxed threshold.
The mineral root solver independently rejects loss of its positive-modulus branch.

The driver rejects cutbacks, nonfinite values, inadmissible phase fractions,
nonpositive Jacobians/densities, excessive mineral-EOS residuals, nonconservative
case-C reaction mass balance, and nonzero solid-mass residuals in B/C. Historical
A/B complete-mass drift is measured, not rejected as a conservation-law failure.
Darcy discharge and reaction discharge are reported separately. The initial
postprocessors execute explicitly before the first step so the initial fluid
mass is observed, not inserted analytically. Raw trajectories and 41-point
pressure profiles are kept in the requested ignored output directory; summary
records are curated only after the selected study passes.

## Frozen plastic state

`validation/scripts/check_matched_state_pressure.py` generates a fresh drained
MOOSE history with the manuscript material (initial cohesion 20 MPa, hardening
100 MPa), verifies it with the existing independent checker, and freezes the
virgin, loaded (axial stretch 0.8), and unloaded (0.9) states. Each pressure probe
retains the full deformation gradient, plastic factor and accumulated multiplier.
Only mineral equilibrium is re-solved. Independent centered energy derivatives
verify the stress, unchanged deviatoric invariant and mean/yield increments.
The artificial coefficient substitution is evaluated at the identical state.
These are trial-state post-processing checks, not new MOOSE return-mapped paths.
The previous evolving-path figure remains a distinct sensitivity demonstration.

## Reproduction

First run the setup-moose-conda status and verify commands, then build with
`make -C moose_app -j1` inside the verified environment. Run the two drivers
with `--output-dir` below `.agent-runtime/`; the density driver accepts
`--study smoke`, `--study main`, `--study spatial` and `--jacobians`.
For the complete reported main comparison use `--study main --time-steps .004 .002`.
The default three-level attempt also includes `.001`: with the recorded strict
nonlinear tolerances its default-globalization A and C runs stopped at 0.668 s
and 0.697 s. B completed. These finer attempts are retained separately and do
not enter the accepted two-level figures. No incomplete trajectory is promoted
to a completed comparison, and no asymptotic order is inferred from two levels.
Use `--curate` only for accepted publication runs. The pressure figure is generated
by `scripts/plot_matched_state_pressure.py` and copied to the website assets.

Both drivers accept `--binary` for an explicitly installed application. On a
relocated prebuilt framework, its compiled data path may no longer exist. In that
case place a byte-identical application launcher under an ignored `runtime/bin/`
and link `runtime/share/moose/data` to the pinned framework's `framework/data`.
Supply the framework, `framework/contrib/hit`, and application library directories
in the process-local `LD_LIBRARY_PATH`. Do not modify the framework or system
library configuration. Execution records include the actual launcher and
application shared-library SHA-256, source hashes, inputs, environment and output
hashes. Failed setup and numerical attempts are retained in the private run tree.

The stricter fine-step attempts are documented in
`reviewer_density_fine_attempts.json`. Default-globalization A and C failed;
B completed. A repeated with nonlinear monitors failed at the same time, and
full Newton without line search also failed later. The reported matched set
therefore uses only the two complete common time levels and the spatial check.
All residual, conservation, admissibility and Jacobian acceptance thresholds
remain unchanged. This record does not claim a complete three-level study.

The main orchestration script gained a separate Jacobian command while its
loaded trajectory coordinator was still running. The compiled model and the
trajectory/audit function bodies did not change. Per-run driver hashes were
captured after execution, so the aggregate execution-provenance record supplies
an explicit correction and identifies a reconstructed launch script kept with
the private raw evidence. The spatial run's observed driver hash matches its
preserved script. The final driver subsequently gained `--time-steps` solely
to reproduce the reported complete subset explicitly; its default attempted
three-level set remains unchanged.
