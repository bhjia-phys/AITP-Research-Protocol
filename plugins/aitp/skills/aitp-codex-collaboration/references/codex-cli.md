# Codex CLI worker workflow

## Verify availability first

Before the first delegation in a session, confirm that the local OpenAI Codex
CLI is installed on `PATH`:

```sh
codex --version
```

If `codex` is missing or reports an authentication error (`codex login` needed),
report the block cleanly and continue locally rather than retrying blindly or
altering credentials.

## Pass prompts safely through scratch files and stdin

Research prompts often contain LaTeX, quotes, Unicode, and multi-line code
blocks that break shell escaping on Windows PowerShell and POSIX shells. Write
the task brief to a temporary file in the host's scratch directory (never
inside the topic's main notes tree) and pipe it into `codex exec` using `-` for
stdin, capturing the clean final reply with `-o <report.md>`.

POSIX shell (`sh` / `bash` / `zsh`):

```sh
codex exec -s read-only --ephemeral -C "<workdir>" -o "<report.md>" - < "<prompt.md>"
```

Windows PowerShell:

```powershell
Get-Content -Raw -Encoding UTF8 "<prompt.md>" | codex exec -s read-only --ephemeral -C "<workdir>" -o "<report.md>" -
```

## Choose command flags by mode

### 1. Independent derivation or check (read-only, clean context)

```sh
codex exec -s read-only --ephemeral -C "<workdir>" -o "<report.md>" -
```

- `--ephemeral` avoids persisting session history and keeps the check isolated.
- Omit the lead's derivation and expected answer from `<prompt.md>` so the
  result is genuinely independent.

### 2. Adversarial review or multi-round formula discussion (read-only, resumable)

Initial round:

```sh
codex exec -s read-only -C "<workdir>" -o "<report.md>" -
```

Focused follow-up on the same thread (pass the session ID when known, or
`--last` when no other Codex session ran in `<workdir>`):

```sh
codex exec resume <session_id> -o "<report-round2.md>" -
```

### 3. Bounded coding or numerical implementation (workspace-write)

```sh
codex exec -s workspace-write --approve-for-me -C "<workdir>" -o "<report.md>" -
```

- Add `--worktree` when isolating multi-file refactors or risky edits inside a
  Git repository so the main working tree stays untouched until reviewed.
- Add `--skip-git-repo-check` only when `<workdir>` is legitimately outside a
  Git repository (for example, a standalone scratch or data folder).
- Never pass `--dangerously-bypass-approvals-and-sandbox` unless the user
  explicitly requests it inside an externally sandboxed environment.

## Model and reasoning settings (two-tier profiles)

Keep model names out of shared Skills; route theory vs. coding tiers via local
Codex profiles under `$CODEX_HOME` (default `~/.codex`), where `-p <name>`
layers `$CODEX_HOME/<name>.config.toml` on top of `config.toml`:

- **Theory / derivation / review (`aitp-theory`):** If
  `$CODEX_HOME/aitp-theory.config.toml` exists, pass `-p aitp-theory` for
  independent derivation checks and adversarial formula reviews.
- **Coding / implementation (`aitp-code`):** If
  `$CODEX_HOME/aitp-code.config.toml` exists, pass `-p aitp-code` for bounded
  coding, refactoring, and numerical scripts.
- **Fallback and explicit overrides:** If neither profile file exists, fall
  back to `~/.codex/config.toml` defaults (optionally raising effort with
  `-c model_reasoning_effort="high"` for hard checks when supported). Always
  honor an explicit `-m <model>`, `-p <profile>`, or reasoning effort requested
  by the researcher for that round.
- If the user's local Codex config loads project hooks, personal memories,
  unrelated MCP servers, or conflicting plugins (including Codex-side AITP)
  that slow down or interfere with worker runs, disable them inside
  `aitp-theory.config.toml` / `aitp-code.config.toml` (for example under
  `[features]` set `hooks = false`, `memories = false`, `plugins = false`, and
  `enabled = false` on unused `[mcp_servers.<name>]` entries), or use
  `--ignore-user-config` only when needed (auth still uses `CODEX_HOME`).

## Worker prompt contract

Include these guardrails in every `<prompt.md>`:

1. **Role boundary:** State clearly that Codex is acting as a background worker
   delegated by the lead session. Prohibit editing `research.md` or any AITP
   living main notes, and prohibit invoking `aitp-gemini-collaboration`,
   external browsers, or nested agent delegation.
2. **Scope and conventions:** Specify exact equations, units, sign conventions,
   target files, and out-of-bounds paths.
3. **Acceptance criteria (for coding):** Name the exact test, lint, or
   numerical sanity commands Codex should run and report.
4. **Compact output format:** Ask for a concise final message suitable for
   `-o <report.md>`:
   - Outcome summary (done / blocked / disagrees)
   - Key equations, counterexamples, or modified file list with locators
   - Verification commands run and observed results
   - Remaining assumptions or uncertainties

## Background execution and landing changes

- In hosts with asynchronous command execution (such as Antigravity's
  `run_command`), launch `codex exec` with a short foreground wait and a
  generous notification timeout so the lead can stay responsive to the user
  without polling.
- When notified of completion, read `<report.md>` first instead of ingesting
  raw terminal logs. Inspect stderr or command output only if the exit code is
  non-zero or `<report.md>` is empty.
- Before accepting `workspace-write` edits, run `git status` and `git diff` in
  `<workdir>` (or inspect the created worktree branch) to verify scope,
  re-check any modified scientific logic with `aitp-verify`, and rerun key
  verification commands locally.
