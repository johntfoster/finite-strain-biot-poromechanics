#!/usr/bin/env python3
"""Audit numbered displays and resolved labels in the canonical manuscript."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DISPLAY = re.compile(r"\\begin\{(equation|align|gather|multline)(\*?)\}([\s\S]*?)\\end\{\1\2\}")


def audit():
    aux = (ROOT / 'paper/build/main.aux').read_text()
    resolved = set(re.findall(r'\\newlabel\{(eq:[^}]+)\}', aux))
    labels, continuations = [], []
    displays = 0
    for path in sorted((ROOT / 'paper/sections').glob('*.tex')):
        source = path.read_text()
        text = re.sub(r'(?m)(?<!\\)%.*$', '', source)
        assert not re.search(r'\\\[|\\begin\{displaymath\}|\$\$', text), path
        for match in DISPLAY.finditer(text):
            displays += 1
            assert not match[2], f'unnumbered display: {path}'
            rows = re.split(r'\\\\(?:\[[^\]]*\])?', match[3])
            pending = 0
            for row in rows:
                if not row.strip():
                    continue
                found = re.findall(r'\\label\{(eq:[^}]+)\}', row)
                suppressed = bool(re.search(r'\\(?:notag|nonumber)\b', row))
                if suppressed:
                    assert not found, f'suppressed labeled equation: {found}'
                    pending += 1
                else:
                    assert len(found) == 1, f'equation row lacks one label: {path}: {row[:80]}'
                    assert found[0] in resolved, f'unresolved equation: {found[0]}'
                    labels += found
                    if pending:
                        continuations.append({'label': found[0], 'preceding_continuation_rows': pending})
                        pending = 0
            assert pending == 0, f'unnumbered final row: {path}'
    assert len(labels) == len(set(labels)), 'duplicate equation label'
    return {'display_environments': displays, 'numbered_equations': len(labels),
            'continuations': continuations}


if __name__ == '__main__':
    import json
    print(json.dumps(audit(), indent=2))
