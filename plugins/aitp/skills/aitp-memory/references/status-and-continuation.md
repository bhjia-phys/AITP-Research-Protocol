# Status, history and continuation

Use the [research cycle](../SKILL.md#the-research-cycle) for status, history,
continuation or a test of what the notes alone can recover.

## Answer status from the records

A status-only request asks where things stand, what is running, or a topic's history
or connections. Answer it from the existing records only: no note creation, on-use
repair or close write-back, even when records look stale. Report stale or conflicting
records instead of editing them.

Distinguish "where did we leave off?" from "is the job running now?".
The first needs the last supported result and unsolved step. The second needs
a live observation where possible. A status entry, remote worktree or file
timestamp cannot by itself establish a current job state. For a thin checkout,
[check storage declarations](cloud-storage.md) without pulling data. If the
question concerns current remote availability, [check live metadata](../../aitp-cloud-storage/SKILL.md#when-to-use-google-drive).
Distinguish a recorded location from a copy observed now and a tested recovery.

Determine the scope the question asks about, such as a topic, a campaign or all its
materials, from the main notes' links and the calculation locations. For a brief
question about where a single argument stopped, follow its Current work pointer,
give the last supported step and the first open one with a link, and flag any
material conflict or pending decision. Short prose suffices.

For a broader status report or an execution check, gather the main
note's current answer and, from Current work, each relevant thread's disposition, date
and next step, following pointer entries to their owning notes; the plan that governs
the work and which phases have evidence; every relevant run, whether queued, running,
failed, finished but not analysed, or unconfirmed, using the [Slurm
guide](../../aitp-research/references/slurm.md) for live checks where a scheduler is
reachable; results waiting for a check; and choices waiting for the researcher.
Distinguish scheduler state from scientific outcome, and keep apart the scientific
frontier, execution state, evidence awaiting interpretation and choices awaiting the
researcher. An entry's date shows when it last changed, not that it is current. Give one
short table with a location for each line, state the coverage and the observation time,
and mark what is unknown.

For connections, use the root note, the README and the links between main notes.

For an earlier stage, follow the finding to its selected deliverable and
supporting evidence. File dates alone cannot identify the version used.
For a past decision, [recover the reason](research-history.md#reconstruct-a-change-of-direction).
For advice on what to pursue, [choose the next test](../../aitp-research/SKILL.md#choose-the-next-test).

## Test recovery from notes alone

Use this when asked to test recoverability or when an authorized handoff or
reorganization specifically calls for a fresh reader. Ordinary recall, edits
and route advice need no reader test. For an independent test, start a reader
without the conversation in [Recovery mode](../../../agents/aitp-reader.md#recovery-mode).
Give only the topic entry, allowed records and neutral question. Keep your
expected answer and the session log out of the test. If an independent reader
is unavailable, label a walkthrough as such.

Compare the reader's answer with the evidence afterwards. Separate missing
records, hard-to-find evidence and a mistaken inference from evidence found.
Fix the cause within editing scope. A failed search alone cannot establish
that a record is absent. This test measures what a newcomer can recover.
A [session audit](process-review.md) uses the log to check fidelity.
Neither test certifies the science or replaces a required preservation review.

## Keep history and connections recoverable

Researchers ask for the key turning points, the current problem, the expected direction
and how topics connect. Answer these from the notes, not from separate status files.

- Keep each consequential decision and its reason where it affects the argument, dated
  where useful: a route change, an abandoned approach, a branch opened or closed. A short
  list of turning points in a main note is optional, for a long account whose history is
  hard to recover. The root holds the turning points and connections across topics.
- The workspace README identifies each topic's location and question. Current answers
  stay in the main notes, next steps in their Current work entries, and the root states
  what they imply for the larger questions. Update the README entry when a topic or a
  relationship is created or changes.
- Comparing a new value with an earlier one follows research's
  [comparison with earlier results](../../aitp-research/references/computational-work.md#compare-with-earlier-results).

## Continue the authorized task

A bare "continue", in any language, resumes the unfinished authorized task and its next
action, using the conversation, the owning Current work entry and the current notes; an
intervening status question does not replace that task. Reuse recovered context only
while it is current: after context loss or relevant external changes, recover the topic
and its plan before acting. It does not override a review the researcher reserved, or
authorize a new campaign. If an entry it reaches is `waiting on the researcher`, name the
pending question in the first lines of the reply and continue only the independent work.

Before another expensive calculation or a newly proposed prerequisite, apply research's
[sustained-branch check](../../aitp-research/SKILL.md#agree-on-consequential-research-choices):
what would complete success establish about the original question? If it would not
advance that question, keep the useful result and reconsider the next step within the
existing agreement. Whenever control returns to the researcher, [close visibly](../SKILL.md#close-the-task-visibly).
