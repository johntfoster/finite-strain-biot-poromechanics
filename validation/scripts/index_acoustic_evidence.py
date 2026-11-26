#!/usr/bin/env python3
"""Index current acoustic evidence separately from preserved older companions."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / 'validation/acoustic_evidence_index.json'
AGGREGATE = 'validation/poroplastic_spatial_stability.json'
CASES = ('baseline_perfect_plastic', 'diagnostic_half_dt_mpi', 'hardening_coarse',
         'hardening_fine', 'hardening_half_dt', 'spatial_fine', 'storage')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    aggregate = json.loads((ROOT / AGGREGATE).read_text())
    entries = []
    for case in CASES:
        raw = Path('.agent-runtime/poroplastic-mandel')
        companion = raw / (case + '_acoustic.json')
        exodus = raw / (case + '.e')
        old = json.loads((ROOT / companion).read_text())
        current_hash = digest(ROOT / exodus)
        assert old['exodus_sha256'] != current_hash, case
        current = aggregate['cases'].get(case)
        if current is not None:
            assert current['acoustic']['exodus_sha256'] == current_hash, case
        entries.append({
            'case': case,
            'historical_companion': str(companion),
            'historical_companion_sha256': digest(ROOT / companion),
            'status': 'superseded; not applicable to the current Exodus bytes',
            'historical_exodus_sha256': old['exodus_sha256'],
            'historical_exodus_recovery': 'original bytes not recovered',
            'current_exodus': str(exodus),
            'current_exodus_sha256': current_hash,
            'current_acoustic_aggregate': AGGREGATE if current is not None else None,
            'current_acoustic_json_pointer': '/cases/' + case + '/acoustic' if current is not None else None,
            'current_result_scope': ('current curated acoustic record' if current is not None else
                                     'no current acoustic record in the curated aggregate; not used for current acoustic claims'),
        })
    out = {
        'schema_version': 1,
        'scope': 'Evidence selection and identity audit, not a new simulation or acoustic replay',
        'current_aggregate': AGGREGATE,
        'current_aggregate_sha256': digest(ROOT / AGGREGATE),
        'historical_records_preserved_unchanged': True,
        'entries': entries,
    }
    OUTPUT.write_text(json.dumps(out, indent=2) + '\n')
    print(f'Indexed {len(entries)} superseded companions; '
          f'{sum(e["current_acoustic_aggregate"] is not None for e in entries)} current aggregate bindings verified')


if __name__ == '__main__':
    main()
