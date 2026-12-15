# Working on AITP

AITP is memory + research skills + learning through direct Skill distillation.
Taste and further modules are future design work. The active implementation is
`plugins/aitp`: Markdown instructions and examples, with host manifests.

## Maintained platforms

Maintain **Codex and Google Antigravity only**. Use one shared Skill tree.
Update the Codex manifest in `plugins/aitp/.codex-plugin/plugin.json` and
the Antigravity manifest in `plugins/aitp/plugin.json` together for a release.
Check Codex marketplace discovery, the Antigravity desktop installer and hooks,
and the Antigravity remote export when changing shared resources. Stage new
resources before testing the export because it reads Git's tracked file list.
Preserve old adapters and historical evidence. Leave Claude Code, DeepSeek
Harness and Hakimi manifests, packaging and compatibility work on hold unless
the maintainer explicitly reopens them. Old adapter versions can differ.

## Local development

Work locally by default on both hosts, including when maintaining AITP
itself. Keep edits, tests and backups on this machine. Skip cloud setup,
remote storage checks, automatic publishing and sync prompts. A one-off
request to publish or transfer files covers only the requested scope.

Keep the [workspace modes](plugins/aitp/skills/aitp-memory/references/workspace-modes.md)
independent of the host. Preserve the no-setup Local path and stable topic
links. Hybrid and Cloud are optional and require explicit opt-in. A paused
agreement stays paused across sessions until the researcher resumes it.
For portable exports, test from a checkout without desktop tools and keep
the export revision aligned with the pinned submodule when applicable.

## Repository scope

The user authorized replacing the legacy ledger implementation with this design
and keeping its Git history. Old stage gates, schemas, CLI contracts, method
cards and recording rituals are historical, not requirements for this tree.
Do not restore them through copied instructions or automatic migration.

Keep the product simple. A substantive research-note revision requires knowing
its complete argument; ordinary recall reads the opening, Current work and only the
links it needs. Record
consequential changes, useful failures and corrected assumptions. No durable
change means no write. Teach reusable procedures directly as focused Skills.
Use ordinary relative links. README explains established material locations;
the main note develops the argument through linked detailed notes and assets.
Reuse those locations rather than imposing a directory template.

For changes here, read the applicable Skill. Keep README and manifests consistent
with the actual active surface. Validate affected Skill frontmatter, manifest
names and links. When a behavior changes, use a small concrete task that could
expose its failure; distinguish a walkthrough from an independent session.
Do not add a runtime or an evaluation framework merely to check Markdown.
Never infer scientific correctness or superiority from packaging checks.

Preserve unrelated changes, original research outputs and archived trial
observations. Public examples must be small, generic and self-contained. Keep
private research and its evaluation records outside the published tree and
outgoing commit history. Core Skills must not depend on workstation assets.
