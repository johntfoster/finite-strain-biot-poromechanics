# AGENTS.md

## Shared workflow dependency

- This paper repository is the primary context. Read
  `.agent/shared/AGENTS.shared.md`; local manuscript, MOOSE, synchronization,
  and validation rules in this file override shared workflow defaults.
- The reusable core is pinned as the `.agent/shared` Git submodule. Route work
  with `tools/agentctl route "<task>"`; shared skills are canonical under
  `.agent/shared/skills/`, and project-specific skills belong under
  `agent_local/skills/`.
- Do not inspect sibling paper repositories unless John explicitly requests it
  or `research-dependencies.yml` declares the exact pinned source needed.

## Portable agent environment

- Treat this file as the sole universal entry point for agent work.
- Resolve every operational path from the repository root. Never record a user
  home directory, machine-specific checkout, or required sibling-repository
  path in a tracked file.
- At the first relevant query, run `tools/agentctl route "<query>"` and use the
  smallest applicable skill and dependency profile.
- Keep generated environments, caches, builds, and run output below ignored
  runtime directories. Commit only source, instructions, tests, reference data,
  and intentional publication artifacts.

## Commit messages as process logs

- For every request to create a commit, use
  `.agent/shared/skills/commit/SKILL.md`, including when committing is one
  step of a larger request. Synthesize the session history before invoking the
  skill's commit helper; the hooks validate the narrative but do not write it.
- Every commit carries the full development narrative, not just a one-line
  summary. The one-line header remains a concise summary; the commit body
  records how the repository moved from the previous commit to this one.
- Before committing, synthesize **every session chat used to develop the
  change since the previous commit** (GitHub Copilot, Codex, OpenClaw, or any
  other agent harness, on any machine). Use commit and message timestamps to
  select the window, and prefer sessions whose repository path or working
  directory matches this repository.
- Use these six body sections, in this order, with substantive content beneath
  every heading:
  1. `Summary`
  2. `What changed & why`
  3. `Alternatives considered`
  4. `Dead ends & backtracks`
  5. `Open questions`
  6. `Next steps`
- If a commit window has no recoverable session trace, say so explicitly
  instead of fabricating a narrative. Use the diff and verification record for
  the factual change summary, and identify which historical reasoning is
  unavailable.
- Sanitize the body. Never include credentials, personal information, or
  private conversation content. Record decisions and technical reasoning, not
  a transcript.
- Draft the body from the session history before writing the header so both
  describe the same change. The `commit-msg` hook validates structure and
  nonempty sections; it does not synthesize or invent the history.
- Install the tracked hooks after every fresh clone or worktree with
  `tools/agentctl hooks install`.

## Agent skill registration

The pinned `.agent/shared/skills` catalog is canonical. Preserve paper-local
skills in `agent_local/skills`. Use the managed shared workflow setup below.
Biot-specific routing, checklists and the MOOSE failure runbook are in
`agent_local/workflows/`; where a shared skill names `agent_workflows/...`,
read the same file under `agent_local/workflows/`. The former
`agent_environment/` compatibility links were removed (recoverable at the
`archive/pre-cleanup` tag).

## Project scope

- Read `VISION.md` at the start of repository work.
- This repository owns the nonlinear-Biot manuscript, its figures, references,
  validation records, manuscript tools, and agent skills.
- The shared nonlinear-Biot MOOSE files are synchronized with the authoritative
  general simulator repository. The manuscript and paper-specific workflow are
  not downstream mirrors.
- Classify work as manuscript, MOOSE implementation, validation, publication,
  or cross-track work. State the immediate owner when a request crosses tracks.

## Manuscript source of truth

- Treat `paper/main.tex` as the canonical root and `paper/defs.tex` as its macro
  file. Interpret `paper/sections/*.tex` only through that root.
- Read `paper/main.tex` and `paper/defs.tex` before interpreting equations,
  notation, labels, citations, or section-local prose.
- Read `agent_local/author_style_profile_2026-07-27.md` before editing prose, captions,
  tables, documentation, or workflow instructions.
- Prefer exact source evidence over memory, PDFs, generated files, or notes.
  Cite manuscript findings as `file:line`.
- If the user cites a rendered equation number, resolve it through
  `paper/build/main.aux`; rebuild first when the auxiliary data are stale.
- Verify external-paper equation and citation claims against the source PDF.
  Store PDFs in `references/pdfs/`, notes in `references/notes/`, and generated
  retrieval state in `.agent-runtime/research/`.

## Manuscript editing rules

- Preserve TeX semantics, macro context, math mode, environment nesting,
  labels, references, citations, and local definitions.
- Number and descriptively label every displayed equation introduced by an
  agent. Keep displays grammatical and punctuated.
- Use `align` for multi-step equalities. Do not write several equality steps on
  one numbered line.
- Do not put multi-line aligned subenvironments inside one visible delimiter.
  Continue delimiters across `align` rows with matching invisible delimiters.
- Use automatic delimiter sizing; do not introduce manual `\big`, `\Big`, or
  related sizing commands.
- Do not introduce helper variables or shorthand unless the user approves the
  new notation or it is essential to the requested result.
- Treat text between `% AGENT-LOCK-BEGIN` and `% AGENT-LOCK-END` as protected
  unless the user explicitly names it as an edit target.
- Write for readers versed in continuum mechanics and poromechanics. State the
  physical purpose, equation, local definitions, consequence, and limiting
  interpretation in that order when practical.
- State contributions positively. Remove drafting-history language and
  rhetorical claims based on what another formulation lacks.
- Render every bibliography DOI as a clickable link to
  `https://dx.doi.org/<doi>` in the compiled PDF (see the `\doi` macro in
  `paper/defs.tex`). Never emit a plain-text, non-hyperlinked DOI.
- A plotted quantity, figure set, or figure filename is consumed in three
  places at once: the generating script under `scripts/`, the manuscript
  figures under `figures/` and `paper/`, and the companion site under `site/` and `examples/`.
  Change all three together in one coordinated edit; never update only the
  script or only the figure.

## Manuscript build

- After every manuscript-source edit, use the `latex-build` skill and build
  from the repository root with `make paper`, which runs:

  ```sh
  latexmk -lualatex -interaction=nonstopmode -halt-on-error \
    -outdir=paper/build paper/main.tex
  ```

- Inspect warnings and visually inspect affected pages, especially displays
  near page boundaries.
- Keep all generated LaTeX output in `paper/build/`. Never commit auxiliary
  files or generated PDFs from that directory.
- Use `paper/build/main.pdf` as the sole manuscript preview. Never create
  renamed manuscript PDFs or source copies to work around a stale preview;
  record revisions with Git commits and reopen the canonical preview.
- Preserve the `% !TeX root` directives in section and macro files. Keep
  SyncTeX enabled (`make paper` passes `-synctex=1`) so PDF viewers retain
  source navigation. Use `latexmk -pvc` for interactive rebuild-on-save.
- Put temporary page renders and review extracts in
  `.agent-runtime/manuscript-review/`, and remove them after inspection.

## Shared MOOSE source contract

- `moose/sync_manifest.json` lists every MOOSE source, header, Mandel deck,
  verification driver, and framework patch shared with the authoritative
  simulator repository. `moose/sync_state.json` records their common hashes.
- Before editing a shared file, run:

  ```sh
  tools/sync_biot_moose.py check
  ```

- Agentic work may edit a shared MOOSE file in this repository. Before
  reporting the edit complete, run:

  ```sh
  tools/sync_biot_moose.py push
  ```

  The push fails if the master copy changed from the recorded base. Resolve
  that conflict explicitly; never overwrite either side silently.
- After changing shared files in the master repository, refresh this repository
  with `tools/sync_biot_moose.py pull`.
- The local master location is supplied with `--master`, the
  `BIOT_MOOSE_MASTER_ROOT` environment variable, or the ignored
  `.agent-runtime/master_repository` pointer written by a successful pull.
  A public clone remains reproducible without that checkout; synchronization
  requires access to both repositories.
- External contributions made without the master checkout remain Biot-side
  patches until they are imported, tested, and re-exported through the master.

## MOOSE implementation

- Before building or running `moose_app/`, use
  `.agent/shared/skills/setup-moose-conda/SKILL.md`. Run its non-mutating
  diagnostic before setup, build, or test operations.
- The formulation uses Q2 displacement and continuous Q1 water pressure.
  Solid partial density equals its reference value divided by the deformation
  Jacobian. The local update supplies intrinsic solid density
  and solid volume fraction. The Mandel problem
  has no pressure enrichment, reconstructed EG pressure material, EG facet
  operator, or pressure stabilization.
- Enforce solid mass conservation pointwise and solve the mineral EOS locally.
  Assemble water storage as the backward difference of complete reference mass.
  Use the matched-logarithmic closed form in the production
  mineral update and verify its fixed-pressure tangent independently with
  `ADConstrainedSkeletonBiotMaterial`, retaining outer MOOSE AD dependence.
- Keep kernels as weak-form residual objects that consume AD material
  properties. Keep constitutive constraints, tensor kinematics, and implicit
  tangents in materials.
- Map every MOOSE object and validation test to the equations and assumptions in
  `validation/equation_to_moose_map.yml` and
  `validation/theory_traceability.yml`.
- Never weaken, skip, or redefine a verification test to obtain a pass.
- Preserve unrelated dirty-worktree changes in both repositories.

## Validation

- Keep implementation verification, analytical Mandel comparison, numerical
  convergence, finite-deformation discrimination, and physical validation
  explicitly separated.
- The required implementation checks are the local implicit-tangent analytical
  and centered-difference comparisons, the PETSc Jacobian comparison, solid
  mass and mineral-EOS residuals, and pressure/displacement comparison with the
  analytical Mandel solution.
- Water pressure and displacement comparisons are spatial profiles at several
  times. Biot-coefficient and density contour figures use two-dimensional
  spatial snapshots.
- Source inputs, analytical reference data, generated run output, curated
  results, and publication figures are distinct artifact classes.

## Repository checks

- Check `git status --short` before editing and preserve unrelated work.
- Use repository-relative paths in instructions, scripts, manifests, and
  configuration.
- Run `tools/agentctl check --profile manuscript` for manuscript tooling and
  `tools/sync_biot_moose.py check` for shared-source integrity.
- For source edits, run the smallest focused test first, then broader validation
  in proportion to risk.

<!-- shared-research-workflow:start -->
## Shared research workflow

Read this repository's `AGENTS.md` and `.agent/shared/AGENTS.shared.md`.
Local scientific scope, source authority, author decisions and acceptance rules
remain controlling. Shared skills are canonical in `.agent/shared/skills/`;
project-specific skills remain in `agent_local/skills/`. OpenCode loads both in
place through `opencode.json`; no copies are made.
Route substantive work with `python3 .agent/shared/tools/agentctl route "<task>"`.
Use the four conditional collaboration checkpoints in `AGENTS.shared.md` when
resuming, applying author corrections, diagnosing numerics or repeating reviews.
After cloning and initializing the pinned submodule, run
`python3 .agent/shared/tools/sync_agent_workflows.py`; use `--check` to audit.
Installation does not authorize manuscript edits, simulations or publication.
<!-- shared-research-workflow:end -->

## Compute: use Slurm

All heavy research compute goes through Slurm; read `~/projects/research/COMPUTE.md` in full
before running anything. Heavy means more than 2 cores, more than ~2 GB, or longer than ~5 min
(MOOSE runs, sweeps, convergence studies, MPI, large Python, `make -j` builds). Submit it with
`sbatch` or `srun` and always give `-J`, `-c`/`-n`, `--mem` (past `sacct` MaxRSS + 25%), `-t` and
`-o` (with `%j`). Never use `nohup`, `&`, `setsid`, `systemd-run`, `tmux` or chain/poll-launch
scripts: use job arrays with `%N` for sweeps and `--dependency` for chains. Never size work to
`nproc`; Krige keeps 2 cores and 28 GB reserved for the harnesses. Krige builds are arm64.
Do not submit jobs until a "compute resumed" notice follows the Krige UID maintenance.
