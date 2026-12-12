# AITP in Google Antigravity

Google Antigravity uses the same `plugins/aitp/skills/` files, `assets/`, and
standard-library Python helpers as Codex, Claude Code, DSH and Hakimi. Its native
[plugin manifest](../plugins/aitp/plugin.json) and root
[lifecycle hooks](../plugins/aitp/hooks.json) live directly in `plugins/aitp/`,
while the shared [agent prompts](../plugins/aitp/agents/) keep their
Claude-compatible frontmatter in the repository and are adapted on install.

## Install from this checkout

From the repository root, run:

```sh
# macOS / Linux
python3 scripts/install-antigravity.py

# Windows (PowerShell / cmd)
python scripts/install-antigravity.py
```

By default this installs into `~/.gemini/config/plugins/aitp/` (`%USERPROFILE%\.gemini\config\plugins\aitp\`
on Windows):

- Copies `plugin.json`, `skills/` (excluding the Codex/Claude-host-only
  `aitp-gemini-collaboration` Skill unless `--include-gemini-collaboration` is
  passed), `assets/`, `examples/`, `hooks/` and `README.md`.
- Adapts the installed copies of `agents/aitp-reader.md` and `agents/aitp-reviewer.md`
  to Antigravity's native subagent frontmatter (`subagent: true`, `mainAgent: false`,
  `tools: [read_file, run_command, manage_task]`) without modifying the repository files.
- Writes the host's Python command (`python` on Windows, `python3` on POSIX; override
  with `--python <cmd>`) into the installed `hooks.json`. Pass `--no-hooks` to omit
  `hooks.json`.

Antigravity loads plugins from `~/.gemini/config/plugins/` automatically on the next
turn or new session, and you can toggle or uninstall `aitp` from the Customizations
page. Installation does not rewrite research notes or grant command permissions.

## Skills, subagents and hooks

- **Skills:** Antigravity discovers the nine top-level Skills installed under `skills/`
  (`aitp-memory`, `aitp-research`, `aitp-verify`, `aitp-writing`, `aitp-distill`,
  `aitp-human-brainstorming`, `aitp-human-learning`, `aitp-codex-collaboration`, and
  `aitp-cloud-storage`).
  The Codex/Claude-host-only `aitp-gemini-collaboration` Skill remains in the shared
  repository for other hosts and is omitted by default on Antigravity install.
  Nested domain methods under `skills/aitp-research/methods/` stay at their canonical
  paths and are reached through relative links from `aitp-research` and `aitp-writing`.
- **Subagents:** `aitp-reader` and `aitp-reviewer` are exposed as read-only subagents
  (`read_file`, `run_command`, `manage_task`). `aitp-reviewer` inspects Antigravity's
  `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`
  (and `transcript_full.jsonl` when `truncated_fields` is present).
- **Hooks ([antigravity_hook.py](../plugins/aitp/hooks/antigravity_hook.py)):**
  - `SessionStart` injects [session-start.txt](../plugins/aitp/hooks/session-start.txt)
    as a system message.
  - `PreInvocation` tracks the user-turn boundary via the latest `USER_INPUT` step in
    `transcriptPath` (falling back to `initialNumSteps`), and detects post-turn
    background-task wakeups (`SYSTEM_MESSAGE` arriving after a completed turn) so
    files edited by background Codex workers are captured without resetting state on
    mid-turn system messages. `tidy.py` turn-start bookkeeping, `Decision needed:`
    follow-up cues and daily over-budget consolidation offers run once per turn.
  - `Stop` runs [tidy.py](../plugins/aitp/hooks/tidy.py) on normal turn completion
    (`terminationReason == "NO_TOOL_CALL"`), parses Antigravity `write_file`/`edit_file`
    tool calls and `Decision needed:` lines from `transcript.jsonl`, maps Antigravity's
    `continuationActive` to `stop_hook_active`, and translates `{"decision": "block"}`
    to Antigravity's `{"decision": "continue", "reason": ...}`.
  - Set `AITP_TIDY=off` (or reinstall with `--no-hooks`) to disable the tidy hooks,
    and optionally set comma-separated `AITP_TIDY_SKIP_DIRS` to skip heavy local
    output directories during `Stop` scans.

## Platform differences

- **Compaction hook:** Antigravity's `hooks.json` does not currently expose a
  `compact` matcher on `SessionStart`, so
  [post-compact.txt](../plugins/aitp/hooks/post-compact.txt) is retained in `hooks/`
  for reference rather than triggered automatically. After `/compact`, invoke
  `aitp-reviewer` explicitly when an independent process review is warranted.
- **Submission and install gates:** [`assets/aitp-gates.rules`](../plugins/aitp/assets/aitp-gates.rules)
  is Codex's execpolicy format; Antigravity relies on its own terminal sandbox and
  command approval gates.

## Verify

Run the standard-library test suites from the repository root or installed plugin directory:

```sh
python plugins/aitp/hooks/test_tidy.py
python plugins/aitp/hooks/test_antigravity_hook.py
python scripts/test_install_antigravity.py
```

And check a direct `SessionStart` invocation from `plugins/aitp/`:

```sh
echo '{"conversationId":"smoke","cwd":"."}' | python hooks/antigravity_hook.py --session-start
```
