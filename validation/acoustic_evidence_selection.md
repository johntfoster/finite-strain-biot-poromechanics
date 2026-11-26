# Selecting acoustic evidence

The current acoustic results are the `cases/<case>/acoustic` objects in
`poroplastic_spatial_stability.json`, bound to their current Exodus input hashes.
The manuscript's sampled stability conclusions use those records. Historical
case-named companion reports are retained for provenance, not substituted for
the current aggregate.

`acoustic_evidence_index.json` identifies seven superseded companions under
`.agent-runtime/poroplastic-mandel/`: `baseline_perfect_plastic`,
`diagnostic_half_dt_mpi`, `hardening_coarse`, `hardening_fine`,
`hardening_half_dt`, `spatial_fine`, and `storage`. Their original Exodus bytes
have not been recovered. Their recorded hashes and numerical values remain
unchanged. The index gives each companion's hash, its historical input hash,
the present same-case Exodus hash, and the applicable current aggregate pointer.
There is no current acoustic aggregate entry for `spatial_fine` or `storage`;
those companions support no current acoustic claim.

Regenerate this identity/selection audit with
`python3 validation/scripts/index_acoustic_evidence.py` when the retained raw
artifacts are available. It checks the five current aggregate bindings and
requires all seven companions to be different-version records. It does not
rerun a PDE calculation or an acoustic replay. A missing historical input is
reported as unrecovered rather than assigned the current input's hash.
