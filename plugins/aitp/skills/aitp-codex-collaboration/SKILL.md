---
name: aitp-codex-collaboration
description: On a Gemini-led host with a local Codex CLI, delegate background independent formula checks, adversarial derivation reviews, and bounded coding or numerical implementation to the local OpenAI Codex CLI (codex exec) while the lead session runs the research discussion and owns AITP notes. Use when a second model check or background coding worker helps the current task.
---

# Work with Codex in the background

Use this during the current task whenever a local Codex (GPT) worker can
independently check a derivation, adversarially review an argument, or execute
bounded coding, refactoring, or numerical implementation while the lead session
(Gemini) manages the researcher's discussion and AITP notes. Explicit requests
such as "让 GPT/Codex 独立推导检查一下", "把这个脚本或代码实现交给 Codex 写",
and standing researcher preferences select this Skill. For a trivial edit or a
step already settled directly in the lead turn, continue locally without adding
a delegation round. In research, reuse the context recovered by
[aitp-memory](../aitp-memory/SKILL.md#the-research-cycle).

## Keep single-lead ownership

- The lead session stays the sole owner of `research.md`, topic openings,
  Current work entries, and living AITP main notes. Never ask Codex to edit
  AITP memory notes or record research decisions.
- Give Codex a bounded role: either a read-only derivation/review report
  written to a scratch output file, or scoped code and script edits inside
  explicitly named files or an isolated Git worktree.
- Prevent recursive delegation: always instruct the Codex worker not to invoke
  browser/Gemini collaboration (`aitp-gemini-collaboration`) or spawn nested
  cross-host delegation loops.

## Choose the mode before dispatching

- **Independent derivation or check.** Use read-only, ephemeral execution
  (`-s read-only --ephemeral`), selecting the user's theory/reasoning profile
  (`-p aitp-theory` when present under `$CODEX_HOME`) or explicit model
  preference. Give Codex only the premises, conventions, notation, and check
  target; withhold the lead's derivation and expected result so the attempt is
  genuinely independent. Ask Codex to derive the result, test dimensions or
  limiting cases, or search for a minimal counterexample. Record exactly what
  context Codex saw when reporting independence.
  Use a clean scratch directory containing only the authorized inputs for
  a blind check. Ephemeral history alone does not hide answers in project
  instructions, notes or prior outputs. If the worker saw the answer, describe
  it as a review of an existing result.
- **Adversarial review or formula discussion.** Use read-only execution
  (`-s read-only`, keeping the session resumable if a follow-up round may be
  needed) with the theory/reasoning profile (`-p aitp-theory` when present).
  Give the specific derivation, equations, and assumptions; ask for the first
  unsupported inference, missing assumptions, sign or factor discrepancies, and
  a discriminating analytical or numerical test.
- **Bounded code or numerical implementation.** Use workspace-write execution
  with automatic workspace review (`-s workspace-write --approve-for-me`),
  selecting the user's coding profile (`-p aitp-code` when present under
  `$CODEX_HOME`), and adding `--worktree` for multi-file or higher-risk edits
  inside a Git repository. Write a concrete task brief before launching:
  objective, physical conventions and units, allowed files or directories,
  forbidden paths (explicitly excluding `research.md` and living notes), and
  the exact tests or numerical checks Codex must run before finishing.

## Dispatch and run asynchronously

Follow [the Codex CLI workflow](references/codex-cli.md) to verify `codex`,
pass multi-line prompts safely through stdin from a scratch file, capture the
final report with `-o`, choose sandbox and reasoning flags, and resume a thread
when a focused follow-up is warranted. Keep shared material minimal and within
the researcher's authorization; keep secrets and unrelated workspace files out
of the brief.

For non-trivial checks or coding tasks, run `codex exec` asynchronously in the
background using the host's command runner so the lead can continue discussing
the topic with the researcher and integrate Codex's output once notified.

## Verify and bring results back

Treat every Codex derivation, review, and code change as an unverified proposal
until checked by the lead:

- Use [aitp-verify](../aitp-verify/SKILL.md) to check consequential
  mathematical claims against the actual equations, limiting cases, or primary
  sources.
- For coding work, inspect `git diff` (or the worktree diff), confirm no
  out-of-scope files or AITP notes were modified, and rerun or verify the
  acceptance checks before relying on the code or landing worktree changes.
- In the reply to the researcher, distinguish clearly between what Codex
  proposed or implemented and what the lead verified, along with any remaining
  uncertainty.
- Follow up once (`codex exec resume`) if Codex exposed a concrete disagreement
  or a small fixable failure; stop when another round is unlikely to change the
  conclusion.
- If `codex` is unavailable, unauthenticated, timed out, or failed, report the
  exact condition and continue locally as far as possible.
- Update the owning AITP note only when warranted by the research cycle and the
  researcher's scope.
