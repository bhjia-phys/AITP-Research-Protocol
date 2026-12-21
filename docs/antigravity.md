# AITP in Google Antigravity

## Remote Agents with a GitHub repository

The same portable export works as repository instructions for Codex Cloud.
Keep the existing export command and directory layout for both hosts.
Link the repository entry to the [workspace modes](../plugins/aitp/skills/aitp-memory/references/workspace-modes.md).
Use the host's actual permissions and available storage tools.

For [Antigravity Remote Agents](https://antigravity.google/docs/remote-agents/),
ship the research Skills with the attached repository. The desktop installer
below is separate. From an AITP checkout, export into a fresh staging directory.

```sh
python3 scripts/export-antigravity-workspace.py /tmp/aitp-remote-candidate
```

Review the result and integrate its contents under the research repository's
`.agents/`, preserving any unrelated customizations. Link the repository
`AGENTS.md` to `.agents/skills/aitp-memory/SKILL.md` and its
[remote guide](../plugins/aitp/skills/aitp-memory/references/antigravity-remote.md).
Validate in a plain checkout without submodules before publication. Start a
fresh remote conversation on the resulting revision. This profile has twelve
top-level Skills with linked methods and standard-library helpers. It excludes
desktop hooks, global configuration and the two desktop collaboration adapters.
The portable `aitp-improve` guidance can prepare an example even when the
remote host cannot open an independent maintenance session.
Review prompts are references, with no assumption of registered agents.
The export records its base revision and actual file digests, including working
edits to tracked files. Stage new resources before a development export.
Use a clean, committed revision for a release. Regenerate when updating the workspace copy. Local plugin updates do
not automatically update an attached repository.

Google Antigravity uses the same `plugins/aitp/skills/` files, `assets/`, and
standard-library Python helpers as Codex. Its native
[plugin manifest](../plugins/aitp/plugin.json) and root
[lifecycle hooks](../plugins/aitp/hooks.json) live directly in `plugins/aitp/`,
while the shared [agent prompts](../plugins/aitp/agents/) keep their
source frontmatter in the repository and are adapted on install.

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

- Copies `plugin.json`, `skills/` (excluding the Codex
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

- **Skills:** Antigravity discovers the thirteen top-level Skills installed under `skills/`
  (`aitp-initial`, `aitp-memory`, `aitp-research`, `aitp-verify`, `aitp-writing`, `aitp-distill`,
  `aitp-improve`, `aitp-human-brainstorming`, `aitp-human-learning`,
  `aitp-notebooklm`, `aitp-translate`, `aitp-codex-collaboration`, and
  `aitp-cloud-storage`).
  The Codex `aitp-gemini-collaboration` Skill remains in the shared
  repository and is omitted by default on Antigravity install.
  Nested domain methods under `skills/aitp-research/methods/` stay at their canonical
  paths and are reached through relative links from `aitp-research` and `aitp-writing`.
- **Subagents:** `aitp-reader` and `aitp-reviewer` are exposed as read-only subagents
  (`read_file`, `run_command`, `manage_task`). `aitp-reviewer` inspects Antigravity's
  `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`
  (and `transcript_full.jsonl` when `truncated_fields` is present).
- **Hooks ([antigravity_hook.py](../plugins/aitp/hooks/antigravity_hook.py)):**
  - `SessionStart` injects [session-start.txt](../plugins/aitp/hooks/session-start.txt)
    as a system message.
  - `PreInvocation` runs before each model call. It finds the latest explicit
    user turn and keeps the same boundary through tool calls and background
    wakeups. When a completed task wakes an idle session, recent paths are
    hints for that invocation only. They carry no attribution or edit authority.
  - `Stop` runs only at normal completion while idle. A recorded file call
    needs a matching file timestamp before [tidy.py](../plugins/aitp/hooks/tidy.py)
    checks local Markdown links. Only a specific gap can request one continuation.
    Review shell and worker outputs as part of the task.
  - Set `AITP_TIDY=off` to bypass both turn hooks, including cache writes and
    transcript reads. `--no-hooks` also omits the session reminder. Set
    `AITP_TIDY_SKIP_DIRS` to comma-separated directory names to skip heavy outputs.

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

Run the standard-library test suites from the repository root.

```sh
python plugins/aitp/hooks/test_tidy.py
python plugins/aitp/hooks/test_antigravity_hook.py
python scripts/test_install_antigravity.py
```

And check a direct `SessionStart` invocation from `plugins/aitp/`:

```sh
echo '{"conversationId":"smoke","cwd":"."}' | python hooks/antigravity_hook.py --session-start
```
