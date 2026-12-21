# Development-session provenance, 21 December 2026

This record extends [session_coverage_2026-09-19.md](session_coverage_2026-09-19.md).
It adds the session stores on Krige (the current OpenClaw gateway) and rescans
Euler and Hamilton for assistants not covered by the September inventory, in
particular Claude. It contains only metadata: application, model identifier,
UTC dates, and truncated session identifiers. It contains no prompts,
responses, or transcript text.

## Scope and method

Sessions were matched to this repository by recorded working directory, using
every historical path: `~/projects/research/finite-strain-biot-poromechanics`,
`~/projects/research/reactive_transport/finite-strain-biot-poromechanics`, the
equivalent paths under the Euler account's home directory, and the `jmps-refresh-*` and
`finite-strain-shared-*` worktrees. OpenClaw sessions without a recorded working
directory were matched by their task label. Only the fields `cwd`, `timestamp`,
`model`, provider, and session ID were read.

| Machine | Store | Result |
|---|---|---|
| Krige | Claude Code projects (`~/.claude/projects`) | 4 sessions, `claude-opus-5-5`, 2026-12-14 to 2026-12-21 (2 are migrated copies from Euler) |
| Krige | OpenClaw agent sessions (`main`, `react`; `claude-cli` runtime) | 10 sessions, `anthropic/claude-opus-5-5`: 5 `react` (2026-09-21 to 2026-09-22), 5 `main` (2026-12-21) |
| Krige | Codex (`~/.codex/sessions`, migrated from Euler) | 12 sessions, 2026-09-19 to 2026-09-24: `gpt-6-astra` (7), `gpt-5.6-terra` (4), `gpt-5.6-luna` (1); `codex-auto-review` (10) is Codex's internal approval reviewer, not an authoring model |
| Krige | OpenCode (`opencode.db`, `storage/`) | 0 sessions in the database; 1 orphaned `session_diff` record (`ses_f3ea8a8e…`, 2026-09-21) with no model metadata |
| Hamilton | Claude Code projects | 1 session (`2a674b87`), `claude-opus-5-5`, 2026-12-11 |
| Hamilton | Codex, OpenCode | no matching sessions |
| Euler | Claude Code projects | 2 sessions (`9303f95c`, `a29d0d71`), `claude-opus-5-5`, 2026-12-14 to 2026-12-18 |
| Euler | Codex | identical to the Krige copies above |
| Euler | OpenCode | 0 matching sessions |

Sanitized Claude Code session IDs: `2a674b87`, `a29d0d71`, `9303f95c`,
`0e246cb9`, `d4831b30`. Copilot and earlier OpenClaw sessions (GPT-5.6 Sol,
DeepSeek V4 Flash) are documented in the September record and were not
re-inventoried.

## Changes to the disclosure

- Added Claude Code (Anthropic) with Claude Opus 5.5 (`claude-opus-5-5`).
- Added Claude Opus 5.5 (`anthropic/claude-opus-5-5`) to OpenClaw, which ran it
  through its Claude CLI runtime.
- Added GPT-5.6 Luna (`gpt-5.6-luna`) to OpenAI Codex.
- OpenCode is not named: its single trace has no model or session record, so
  it does not establish model use.
