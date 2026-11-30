# Durable goal: JMPS manuscript revision

## Objective and authority

Complete a verified revision of *Pressure coupling and the Biot coefficient in
finite-strain poroelasticity and poroplasticity*, with a compiled clean manuscript,
a compiled LaTeX difference against the original submitted manuscript, and a
professional point-by-point response that identifies actual changes by revised
section, equation, figure, and page. Number **all displayed equations throughout
the revised manuscript**, including previously unreferenced displays. Retain this
numbering in the manuscript rather than creating a differently numbered review
copy.

Goal identifier: `jmps-MPS-D-26-01459-revision-2026-11-25`.
The author authorized the revision, delegated repository editing, and Git commits
on 2026-11-25. The submission deadline recorded in the private decision letter is
2026-12-25. The goal does not authorize submission to the journal, correspondence
with the journal or other people, publication of private reports, or unrelated
repository changes.

## Ownership and repository boundaries

React is the supervisor. Each editing work package is assigned to a repository-
based Codex agent that reads `AGENTS.md`, the pinned shared instructions, the
manuscript root and macros, and the applicable skills before editing. One agent
owns the working-tree write lease at a time; independent read-only investigations
may proceed in distinct runtime directories. The supervisor reviews artifacts,
verification records, and commits before assigning the next dependent package.

Work remains in this repository on `revision/jmps-2026-11-25`. Preserve all
pre-existing dirty files without staging, stashing, cleaning, or resetting them.
The private baseline records their exact contents. Follow the shared MOOSE
synchronization contract for any later authorized implementation edits. Do not
inspect or change sibling repositories outside that contract or an exact declared
dependency. Keep runtime evidence and private journal correspondence untracked.

## Baselines and durable state

- Pre-revision repository commit: `9e469c871ccf833287771e447b90761cc5c5ab03`.
- Archived September 19 manuscript source matches commit
  `1af7656a070bead869d9b076f8a19dedc64329c2`: all 46 Git-backed archive files are
  byte-identical; the additional `paper/main.bbl` is generated bibliography output.
- The archived September 19 source is the **author-confirmed submitted baseline**
  as of 2026-11-30, corroborated by the identical contemporaneous author-sent
  PDF. This is author attestation, not independent retrieval of portal bytes.
  Retain the subsequent September 23/24 density and fluid-storage changes in
  the revision and compare against September 19, not September 24.
- Sanitized baseline metadata: `provenance/jmps-revision-baseline-2026-11-25.json`.
- Immutable private baseline: `.agent-runtime/jmps-revision-2026-11-25/baseline/`.
- Live checkpoint: `.agent-runtime/jmps-revision-2026-11-25/checkpoint.json`.
- Resume procedure: `.agent-runtime/jmps-revision-2026-11-25/supervisor-resume.md`.

The checkpoint records active owners, stable session/runtime identifiers,
continuation guard, current phase, point dispositions, review snapshots, commands,
commits, pending actions, and delivery receipts. A saved checkpoint is not evidence
of an active worker, scientific acceptance, or completed delivery.

## Work packages

1. **Baseline and sources.** Confirm the journal-upload baseline; preserve source,
   PDF, reports, private decision, and prior dirty state with hashes. Verify exact
   original literature sources before final equation-attribution claims.
2. **Constitutive explanation.** Clarify energy normalization, natural variables,
   pressure versus mineral mean stress, admissible variations, complete energy
   comparison, and stress/coefficient correspondence under matched assumptions.
   Distinguish recovered results from the paper's specific contributions.
3. **Controlled numerical evidence.** Isolate density-field elimination while
   retaining the same fluid time discretization, then isolate the conservative
   complete-mass update. Compare fixed-state plastic driving stress and yield
   response separately from evolving plastic loading paths. Preserve production
   equations and acceptance thresholds unless a demonstrated defect requires a
   documented correction.
4. **Manuscript integration.** Integrate verified results, sharpen the literature
   discussion, reduce repetition, move supporting algorithm details where
   appropriate, and number every display with stable labels. Keep figures,
   generators, and documented consumers synchronized.
5. **Response and traceability.** Cover every substantive and editorial point in
   both reports. The private matrix has 19 initial assessment identifiers; retain
   reviewer numbering and clarify that A's subdivisions are assessment identifiers.
   Each disposition cites evidence and actual revised locations. Do not present
   text already in the submission as newly added. Suggested numbering response:
   “We have numbered all displayed equations throughout the revised manuscript to
   facilitate review and cross-reference.”
6. **Scientific review.** Freeze an immutable manifest-bound candidate and obtain
   three fresh independent simulated AI reviews, with complementary derivation,
   numerical-evidence, and exposition/notation emphasis. Each assesses overall
   readiness, sees only its snapshot, and writes only its own report. Require at
   least two of three exact `ACCEPT` verdicts **and** resolution of every
   substantiated major defect. `MINOR REVISION` is not an acceptance. Repeat on a
   new snapshot after scientific changes; never combine votes across snapshots.
7. **Editorial cycles and final review.** After scientific acceptance, perform
   three distinct Foster prose-only review/edit cycles, each with memo,
   disposition, structural/digit-literal preservation checks, build, and visual
   inspection. Re-freeze and obtain three fresh independent final reviews under
   the same acceptance threshold. Scientific edits reopen scientific review.
8. **Final package and delivery.** Build the clean manuscript, professional
   response, numbered-equation crosswalk, and `latexdiff` PDF/source from the
   verified original source to the accepted final source. Verify all response
   references against the final rendered PDF and inspect every changed page.
   Package the sources, relevant reproducibility evidence, and a SHA-256 manifest.
   Deliver the requested PDFs to the author and record actual attachment receipts
   and matching hashes. Do not submit to the journal.

## Commit and evidence policy

Every coherent authorized change receives a Git commit after its appropriate
checks. Use `agent_environment/skills/commit/SKILL.md` and the repository helper,
with all six substantive process-log sections and truthful model/session metadata.
Do not bypass hooks, modify persistent safeguards without authority, rewrite
history, or include unrelated work. Existing manuscript authorization permits
scoped use of the documented manuscript-edit mechanism; retain the original
persistent freeze setting. Keep private reports and raw chat out of Git.

Distinguish algebraic consistency, implementation checks, analytical comparison,
convergence, finite-deformation demonstrations, and physical validation. Report
only executed and recorded results; preserve failed and inconclusive cases.
Historical results are not fresh reruns. Every numerical claim must trace to
source revision, inputs, command, parameters, and output artifacts.

## Completion gate

The goal remains active until the point-by-point matrix is complete, the actual
revision and required studies are verified, scientific review and three editorial
cycles and final re-review pass, all requested artifacts compile and match the
accepted snapshot, each authorized change is committed, and delivery is confirmed.
Only then may the supervisor mark the goal complete and disable its continuation
guard. Report an unresolved baseline, source, numerical, review, or orchestration
blocker explicitly; do not substitute a checkpoint, favorable review count, or
build success for the missing gate.

## Source and baseline update — 2026-11-30

The author supplied the original Gajo–Denzer paper and confirmed the September
19 submission baseline. Original Eq. (29), its drained-stress definition and
matched elastic assumptions have been checked; the existing constitutive map
is unchanged. See `references/notes/gajo-denzer-original-verification-2026-11-30.md`.
All 42 audited production headers/sources and principal input decks retain the
September 24 bytes, including the September 23 density elimination and complete
reference-fluid-mass update. The new author-review package still requires its
fresh final review, build/package checks, and delivery; the source-access and
author-identification questions are resolved without claiming portal-byte
retrieval or journal submission.
