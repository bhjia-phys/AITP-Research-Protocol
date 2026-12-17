# Independent process review procedure

Detailed invocation and follow-through rules for
[independent process review](../SKILL.md#independent-process-review) using the
read-only [AITP reviewer](../../../agents/aitp-reviewer.md).

Review the record from the session log and files independently of the
lead's summary. Check completeness, soundness, preservation and coherence.

| Signal | Why the record must be faithful now |
| --- | --- |
| Handoff, session end or delegation | The next reader will not have this conversation |
| A consequential gap after compaction | A research change may be missing or later evidence calls an earlier check into question |
| Outside reliance on a recent change (submission, manuscript, decision) | An error would leave the session |
| Researcher requests a session or cross-session review | Audits uncovered gaps or cross-session contradictions |

## Coverage rules

- At handoff or when compaction leaves a material gap, cover gaps in earlier reviews and revisit prior findings
  and claims affected by later evidence. Check the researcher's questions across the
  session.
- Use the full available interval when prior coverage cannot be established or the
  researcher requests it.
- Skip routine steps and ordinary status answers unless the requested review includes
  them. Read-only work is not exempt, but a "do not edit" instruction turns the
  corrections into a report.
- A host reminder or an orchestrating agent may raise the same signals; the review
  does not depend on who starts it.

## Launching the reviewer by host

Start the reviewer without the conversation, instruct it to follow
[aitp-reviewer.md](../../../agents/aitp-reviewer.md), and pass **only** the absolute
path of the session log and the signal that prompted the review — no author summary
and no manual interval, since it finds its own scope in the log:

- **Google Antigravity:** Invoke the `aitp-reviewer` subagent directly and pass
  `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`
  (noting `transcript_full.jsonl` alongside it when `truncated_fields` is present).
- **Codex:** Start a subagent with `fork_turns="none"` and pass
  `$CODEX_HOME/sessions/*/*/*/rollout-*-$CODEX_THREAD_ID.jsonl`.

Only independent work continues meanwhile. For a solo-only or unavailable review,
hand off the evidence and name the uncovered scope; identify any checks performed by
the author as such. Substantial main-note restructuring still waits for its
independent preservation review.

## Reviewing across sessions

When the researcher asks for a review across sessions (such as "review this week"),
give the reviewer the requested period and, oldest first, the session logs in that
period that worked in the research:

- **Google Antigravity:** Conversation transcripts under
  `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`
  whose workspace or touched paths belong to the research.
- **Codex:** Rollouts under `$CODEX_HOME/sessions/YYYY/MM/DD/` whose first line names
  a working folder in the research.

Without a named period, continue from the coverage the last such review reported, or
ask. Cross-session review runs on request at a natural pause, not as a background
process.

## Assessing and applying findings

Assess the reviewer's findings as
[aitp-verify](../../aitp-verify/SKILL.md#assess-another-models-review) describes and
apply the valid ones yourself as the only writer:

1. Reread the affected passage in context.
2. Revise the owner once and any uses whose meaning changed (replace or qualify
   rather than append), then reread the result.
3. Turn any consequential finding you cannot resolve into a qualification beside the
   claim it affects; take scope and contested interpretations back to the researcher.
4. Write no review records into the notes; one line of your close states what the
   review found and changed.
