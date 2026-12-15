# Building the application

Every MOOSE run in these examples uses the application in `moose_app/`
(`nonlinear_biot_ad`). Build it once, then follow the page of the example you
want to reproduce. Run every command from the repository root.

Re-drawing a figure from the curated evidence in `validation/` does not need
MOOSE: Python 3.10 or later with NumPy and Matplotlib, and LuaLaTeX for the
PGF figures (step 5), are enough.

## Option A: Codespaces or the published container

[Open in GitHub Codespaces](https://codespaces.new/johntfoster/finite-strain-biot-poromechanics)
(8 cores, 64 GB storage or larger). The image
`ghcr.io/johntfoster/finite-strain-biot-poromechanics` already contains the
pinned conda environment, the compiled MOOSE framework and the application.
On startup `.devcontainer/post-create.sh` links the framework to
`.agent-runtime/moose` and runs `make build`, which reuses the image's
application when every application source, patch and build file still has the
recorded hash (`tools/prebuilt_app.py use`) and otherwise rebuilds the
checkout against the installed framework. Follow
`tail -f .agent-runtime/codespace-setup.log` until `Ready` appears. For an
immutable environment, use the image digest of a `sha-COMMIT` tag rather than
`latest`.

## Option B: local installation

### 1. Clone with the shared workflow submodule

```sh
git clone --recurse-submodules https://github.com/johntfoster/finite-strain-biot-poromechanics.git
cd finite-strain-biot-poromechanics
```

(`git submodule update --init --recursive` in an existing clone.)

### 2. Conda environment and MOOSE framework

```sh
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh status   # inspect only
make setup                                                                  # = bash tools/setup_reproduction.sh
```

`tools/setup_reproduction.sh` creates the `moose` conda environment (a local
Miniforge is installed if needed), checks out and builds the MOOSE framework
under `.agent-runtime/moose`, installs the tested package versions and fails
unless the framework is at the tested commit:

| Component | Version |
| --- | --- |
| MOOSE framework | `abafb58b67a6037c6723ffeb19647c84484466da` |
| `moose-dev` / `moose-libmesh` / `moose-tools` | 2026.02.20 / 2026.02.18_f8a1758 / 2026.02.16 |
| PETSc | 3.24.4 |
| Python packages | numpy 2.4.2, scipy 1.17.1, sympy 1.14.0, pandas 3.0.1, matplotlib 3.10.8, pyyaml 6.0.3 |

The same list is recorded in `validation/provenance.yml`
(`required_environment`). Building the framework takes most of an hour. To use
an existing checkout, set `MOOSE_FRAMEWORK_PATH` or link it at
`.agent-runtime/moose`; the setup script still checks its commit.

### 3. Build the application

```sh
make build              # BUILD_JOBS=4 make build for a parallel build
```

This runs `python3 tools/prebuilt_app.py use` (only meaningful inside the
container image) and otherwise
`moose_conda_env.sh run -- make -C moose_app -j$BUILD_JOBS`, producing
`moose_app/nonlinear_biot_ad-opt` and `moose_app/lib/libnonlinear_biot_ad-opt.so`.
The build links against the prebuilt framework and never rebuilds it.

### 4. Test

```sh
make test
```

runs the MOOSE test harness in `moose_app/` (including the active AD Jacobian
checks). The two heavy coupled calculations are left to the example drivers.

### 5. LaTeX for the figures

The plot scripts typeset each figure as PGF through
`.agent/shared/tools/figures/texfig.py`, which needs LuaLaTeX.
`python3 tools/provision_latex.py` installs a TeX toolchain with the host's
package manager (step 2 already calls it).

## Running drivers and MOOSE

Run drivers inside the conda environment so that they find the application's
libraries and the same Python packages:

```sh
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- python3 <driver> ...
.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh run -- \
  moose_app/nonlinear_biot_ad-opt -i <input>.i
```

Drivers write generated decks and raw results under `.agent-runtime/`, which
Git ignores, and write curated evidence to `validation/` only when given
`--curate` and every check passes. Each example page lists the driver
arguments used for the manuscript and copies of the generated decks.

If the prebuilt framework has been moved after it was compiled, its recorded
data path no longer exists. `validation/controlled_comparison_notes.md`
describes the process-local workaround used for the November 2026 runs
(a byte-identical launcher under an ignored `runtime/bin/`, a link to the
framework's `framework/data`, and `LD_LIBRARY_PATH` set for that process only).

## Everything at once

```sh
make reproduce
```

runs the derivation checks, tests, every publication driver (including the
extended stability matrix), the figures, the manuscript, provenance and the
repository audit. The extended coupled calculations take hours;
`POROPLASTIC_MPI_RANKS` sets their MPI ranks.
