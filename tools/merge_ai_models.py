#!/usr/bin/env python3
"""Add models recorded in commit history to provenance/ai-use.yml.

The paper keeps its own disclosure wording (tools/update_ai_disclosure.py), so
it cannot use the shared generator's write mode. This script runs only the
shared registry merge: models named on `AI model(s):` lines of
manuscript-affecting commits, and of the pending commit message, are added to
the registry when absent. The local generator then renders the statement.

    python3 tools/merge_ai_models.py [--pending-message FILE] [--check]
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / ".agent/shared/tools/ai_disclosure.py"


def shared_module():
    spec = importlib.util.spec_from_file_location("shared_ai_disclosure", SHARED)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pending-message", type=Path, metavar="FILE")
    parser.add_argument("--check", action="store_true", help="fail if the registry lacks recorded models")
    args = parser.parse_args(argv)
    if args.pending_message is None and os.environ.get("AI_DISCLOSURE_MESSAGE_FILE"):
        args.pending_message = Path(os.environ["AI_DISCLOSURE_MESSAGE_FILE"])
    shared = shared_module()
    path = ROOT / shared.REGISTRY
    original = path.read_text(encoding="utf-8")
    registry = shared.load_registry(ROOT)
    if not (registry.get("history") or {}).get("derive_tools", True):
        return 0
    first = shared.first_manuscript_commit(ROOT, registry["manuscript_paths"])
    since = (registry.get("history") or {}).get("since_commit") or first["commit"]
    pending = args.pending_message.read_text(encoding="utf-8") if args.pending_message else None
    table = shared.load_table()
    observed = shared.history_models(ROOT, registry["manuscript_paths"], since, pending, table)
    for note in shared.merge_history(registry, observed, table):
        print(f"ai-disclosure: {note}", file=sys.stderr)
    merged = json.dumps(registry, indent=2, ensure_ascii=False) + "\n"
    if merged == original:
        return 0
    if args.check:
        print(f"stale registry: {shared.REGISTRY} lacks models recorded in history", file=sys.stderr)
        return 1
    path.write_text(merged, encoding="utf-8")
    print(f"updated {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
