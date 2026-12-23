# Companion-site goal: an inspectable, reproducible preprint

Set on 14 December 2026 as a durable goal separate from the scientific and
revision goals of the paper. It runs alongside the manuscript work and never
edits `paper/`, the bibliography, the theory or `moose_app/` behaviour. When
this goal needs a change in those scopes, it is recorded under "Requests to
the paper" below.

## Objective

Publish the manuscript as an HTML preprint on GitHub Pages with Tufte-style
margin notes, built with the same shared tools and features as the sibling
paper (four-phase compressible fracture):

1. Every numbered equation that has a C++ implementation in `moose_app/`
   carries a **C++** margin note. Clicking it slides a wide inspector in from
   the right that shows the implementing source with highlighting, scrolled to
   the line that evaluates the equation, the whole file scrollable, with tabs
   when several objects implement it.
2. Every figure and table produced by a verified example carries a **RUN**
   margin note that opens that example's reproduction page in the inspector.
3. Every example has its own page with the complete recipe: MOOSE inputs,
   deck generators, drivers, curation and plotting scripts, commands, cost and
   outputs, with every file viewable, plus a setup page for building the
   application.
4. Every figure is reproducible from a clean clone with `moose_app/` as
   committed, and each page says honestly what has and has not been rerun.
5. Hovering an equation reference for one second (or focusing it) shows the
   equation in a popup; citations show their bibliography entry with a DOI
   link, section references the heading and first paragraph. Clicking still
   jumps to the target.
6. Every equation with an independent derivation check carries a **SymPy**
   margin note that opens the check at its line, with the identity it proves
   and the command that runs it. Numerical identity checks are labelled as
   numerical in their statements.
7. On wide screens, body paragraphs, the abstract and captions break lines and
   hyphenate exactly as the PDF does (`"exact_line_breaks": true`, LuaLaTeX).
8. A live preview follows the PDF build while writing and reviewing
   (`watch.py`), with Ask questions queued to the agent.
9. The tooling is shared: the tools live in the workflow core at
   `.agent/shared/tools/preprint_site/` (skill `preprint-companion-site`), and
   everything specific to this paper lives in `site/` (`site.json`, `data/`,
   the rendered `manuscript/`), `examples/` and this file.

## How the site is built

| Step | Where | Command |
| --- | --- | --- |
| PDF (equation numbers, bibliography) | local | `make paper` (latexmk -lualatex into `paper/build/`) |
| Figures (PGF + PDF beside it) | local | `make figures` |
| Manuscript HTML and figures (TeX, tex4ht, pdftocairo) | local, output committed in `site/manuscript/` | `python3 .agent/shared/tools/preprint_site/render_manuscript.py` |
| Code anchors | local | `python3 .agent/shared/tools/preprint_site/refresh_anchors.py [--check]` |
| Site assembly (standard-library Python) | CI and local | `python3 .agent/shared/tools/preprint_site/build_site.py [--output DIR]` |
| Live preview | local only | `python3 .agent/shared/tools/preprint_site/watch.py` |
| Deployment | GitHub Actions `pages.yml` | push to `main` (author authorization required) |

Data: `site/site.json` holds the per-repository settings;
`site/data/equation-anchors.json` binds equation labels to source lines;
`site/data/derivation-checks.json` binds them to the derivation checks in
`validation/scripts/check_stress_trace_biot_fraction.py` (SymPy) and
`validation/scripts/check_stress_trace_derivation.py` (numerical);
`examples/<id>/example.json` and `README.md` describe each example and
`examples/SETUP.md` the build. The builder fails on a derivation anchor that
does not occur exactly once or a label not in the manuscript, and reports
`missing in <example>` for any listed file that does not exist.

## Acceptance criteria (status 14 December 2026)

- [x] Manuscript renders with the PDF's equation numbers, references and
      figures: 0 TeX errors, 0 unresolved references, 108 display blocks,
      10 figures, 29 of 30 bibliography entries with a DOI link.
- [x] C++ margin notes: every one of the 174 numbered equations has an
      entry; 55 are anchored to the evaluating lines (32 high, 19 medium,
      4 low confidence) and the other 119 carry a note explaining why there
      is no implementation; `refresh_anchors.py --check` passes.
- [ ] Code anchors marked medium or low confidence (34 implementation
      entries) reviewed by the author.
- [x] One reproduction recipe per figure and table: five examples cover all
      ten figures and the one table; every listed file exists (checked with
      the builder's `load_examples()`, 0 missing).
- [x] Derivation-check data: 24 checks in two scripts map to 31 equation
      labels; every anchor occurs exactly once and every label exists in the
      manuscript (checked with the builder's `load_derivations()`). Both
      scripts were run on 14 December 2026 and pass.
- [ ] Derivation-check mappings marked `confidence: medium` reviewed by the
      author (9 of 24 checks).
- [x] Equation, citation and section hover popups checked on the built site
      (headless probe: equation display, bibliography entry with a doi.org
      link opening in a new tab, appendix title and first paragraph).
- [x] No display wider than the text column (probe: 0 of 108 blocks wider
      than the 624 px article).
- [x] PDF line breaks: 220 of 261 body paragraphs set line for line from a
      capture identical to the published PDF (3785 lines).
- [x] Live preview runs against this paper's PDF build (`watch.py`); Ask
      hook installed locally in `.claude/settings.json`.
- [x] Shared tools used from `.agent/shared/tools/preprint_site/` (core
      v0.9.0); the paper keeps only `site/`, `examples/` and this file.
- [x] `pages.yml` deploys with the shared `research-site.yml` and
      `preprint_site/build_site.py`.
- [x] Every figure drawn with matplotlib and exported to PGF (`texfig`),
      transparent, typeset in the paper's fonts; `texfig.py --audit`
      reports 0 nonconforming figures.
- [x] `audit_site.py` reports 0 failing features.
- [ ] Every published figure regenerated with the committed `moose_app/`:
      all ten plot scripts rerun from the curated evidence give PGF files
      byte-identical to `figures/`, and the Mandel and controlled-density
      curations were rerun from the raw run output byte for byte, but no MOOSE
      run was repeated for this site (see the table).
- [ ] Every required input tracked: generated decks are regenerated
      byte-identically by the tracked drivers (copies in `examples/*/inputs/`),
      but raw Exodus output above 5 MB (e.g. the Mandel `large_fine.e`) stays
      in ignored `.agent-runtime/`, so curation from a clean clone needs the
      MOOSE runs.
- [ ] Deployed site checked: links, inspector on desktop and narrow screens.

## Status of each example (14 December 2026)

| Example | Figures and tables | Code used for the published result | Rerun for the site | To reach full reproducibility |
| --- | --- | --- | --- | --- |
| implicit-poroplastic | `fig:implicit-poroplastic-history`; feedback sweep archived (removed from the manuscript) | binary `43985895…`, commit `9e469c8` (24 Sep 2026) | plot script (PGF identical); deck generation (identical); 46 raw output hashes match | Rerun `make plastic` with the current build and compare the CSVs. |
| matched-state-pressure | archived probes (removed from the manuscript; result stated in `sec:plastic-loading-incremental-rate`) | library `fd7f006b…` = current local build (26 Nov 2026) | plot script (PGF identical); deck generation (identical); raw `pressure.csv` hash equals the curated CSV | Rerun the driver from a clean clone without the relocated-framework launcher. |
| elastic-mandel | `tab:mandel-parameters`, `fig:mandel-pressure-profiles`, `fig:mandel-displacements`, `fig:mandel-finite-deformation`, `fig:mandel-normalized-biot-contours` | binary `43985895…`, commit `9e469c8` (24 Sep 2026) | table values read from the deck; curation from raw output (5 CSVs identical); plot script (4 PGF identical); deck generation (identical) | Rerun `make mandel` (about 36 min) with the current build. |
| controlled-density | archived comparison (removed from the manuscript; reported in the response to reviewers) | library `fd7f006b…` = current local build (26 Nov 2026) | curation from raw output (4 files identical, raw hashes verified); plot script (PGF identical); B and C decks identical, A differs only in a header comment | Rerun the nine runs (about 13 min); the dt = 0.001 s level fails for A and C. |
| poroplastic-mandel | `fig:poroplastic-mandel-biot-ratio`, `fig:poroplastic-mandel-history` | binary `43985895…`, commit `9e469c8` (24 Sep 2026); all 19 hashed sources unchanged | plot script (2 PGF identical); 9 raw output hashes match; deck generation (identical) | Rerun `make plastic-flow` (about 45 min); curation from raw output has no separate entry point. |

The supplementary figures written by `make figures` (`poroplastic_delta_b`,
`poroplastic_b_feedback`, `poroplastic_load_unload`,
`tensorial_load_unload`) are not in the manuscript and have no example.

## Requests to the paper

- The symbolic check of the Gajo correspondence
  (`sec:gajo-elastic-equivalence`, `sec:gajo-complete-energy`) exists only in
  the private review tree under `.agent-runtime/`; promote a current version
  to `validation/scripts/` if those appendix equations should carry SymPy
  notes. No tracked script checks the plastic-power identities either.
- `check_stress_trace_derivation.py` checks the energy-to-stress relations
  numerically at virgin elastic states only; a fixed-plastic-state tensor
  check (J^e = J/a^p, F^p ≠ I) would cover `eq:matched-logarithmic-single-prime-stress`
  in the plastic case.
- The docstring of `check_stress_trace_biot_fraction.py` gives the run command
  through the shared skill path; the wrapper lives at
  `.agent/shared/skills/setup-moose-conda/scripts/moose_conda_env.sh`
  (the script also runs with any Python that has SymPy).
- `scripts/curate_mandel_profiles.py` raises after writing when its outputs
  lie outside the repository (it prints them relative to the root).
- `moose_app/test/tests/reviewer_density_comparison/independent_rate.i` had its
  header comment changed after the published runs; harmless, but the recorded
  deck no longer regenerates byte for byte.
