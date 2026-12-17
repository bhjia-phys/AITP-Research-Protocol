# Hand work to another session or model, and work in parallel

A hand-off prompt lets a fresh session or another model continue without this
conversation. Write it so that the receiver could act on it alone. When the receiver will
read the notes, the updated main note is the handoff: give the prompt only what the notes do
not say, and leave no dated hand-off files in the topic.

## What the prompt contains

- **Where:** the repository or topic folder, the branch, and the main note to read first,
  with the parent passage the work serves.
- **Instructions:** one line naming the repository's instruction file and AITP's
  [research cycle](../SKILL.md#the-research-cycle), by path or host invocation, so that
  the receiver works the same way. Do not restate their content or describe their steps.
- **Code state:** for code work, identify the [checkout to resume](source-checkouts.md#finish-or-resume-a-change),
  its revision, pending edits and any worktree still in use. When the
  notes are under [version history](version-history.md), also the commit the receiver
  should compare against.
- **Question and current state:** point the receiver to the opening, owning Current
  work entry and relevant plan phase. If the receiver cannot read those files, include
  their essential content within the agreed sharing scope, including outstanding
  evidence and decisions.
- **Task:** what to produce or decide, and what counts as done.
- **Constraints:** what must not change, such as existing functionality, original outputs
  or a frozen branch, and what is authorized, such as submitting jobs.
- **Files and evidence:** exact paths for the inputs, scripts, reports and figures needed,
  with the inspected revision or dated snapshot, distinguished from later changes that
  were not inspected.
- **Across machines:** include the [storage evidence](cloud-storage.md) only
  for dependencies of the next step. Give the run-relative path, expected
  digest, availability and tested recovery scope. Name the writer of any
  shared note or inventory. Recheck the base before combining concurrent edits.
- **Live work:** existing jobs and their run reports, who owns submission and integration,
  and which files the receiver may edit and which stay with the coordinator.
- **Checks:** how the receiver should verify its own result.
- **Stop and report:** when to stop and ask, and what to report back.

## Review findings while a team is working

During authorized parallel work, a member can ask the relevant reviewer for help as
soon as an obstruction affects an inference. Point to the last justified step, the
first disputed step, and a check that could settle it. Reviewers can raise a
substantive issue even while execution is succeeding. Tell the lead which other work
depends on the disputed premise. Use direct messages where available and leave a link
from the owning note when an issue affects how another session should resume.

The lead can pause a dependent scan within the agreed scope while another member
tests its premise. Explain which conclusions still hold and who needs the correction.
A reviewer who helped construct a replacement shares its provenance. For a consequential
result seek another route to check it. Retain the evidence with the scientific account
and the consequential route change in the existing stage plan. To test a handoff, give
a fresh reader just the main note and its links and compare the recovered claim,
limitation and next discriminating test.

## What to leave out

Leave out this conversation's history, internal process vocabulary, skill names beyond the
instructions line, and anything the receiver can read in the main note. Point to notes
instead of pasting them. A prompt that a researcher can read in one screen is usually right.

## Work in parallel

Divide work only when it is authorized and the parts can proceed under compatible
assumptions without each other's unfinished result. Two workers changing a shared
numerical definition are not independent because their files differ; independent
reviewers of one draft are.

Before assigning a team's first derivation or run, the lead checks whether the
question and the physical meaning of its observable were agreed or delegated.
If the choice is open, use [question framing](../../aitp-human-brainstorming/SKILL.md#decide-whether-a-human-answer-is-needed)
with the researcher. Revisit the same choice when a review proposes a new objective.

1. Before work divides, the coordinator states the shared question, the conventions every
   part must use, the allowed files, run and submission ownership, dependencies and
   stopping conditions.
2. Each substantive note or code change has one writer. The parent note, the root note and
   the shared knowledge index have one integrator. Shared inputs and baselines stay
   protected, and new runs get their own locations.
3. Workers return their result, assumptions, evidence locations, the checks actually made,
   unresolved issues and the proposed implication for the parent. They do not rewrite the
   shared parent or index themselves; their branch notes remain the durable accounts.
4. The integrator reads the latest files, checks that conventions and assumptions are
   compatible, verifies consequential claims, tests combined code when needed, and writes
   the parent implication once, preserving concurrent edits. A clean text merge is not
   evidence that the results fit together.
5. A conflict the evidence cannot resolve stays visible as an open scientific question;
   do not average incompatible results into a conclusion.

A standing team, a lead with members that keep their context across a piece of work,
follows the same rules. The lead is the integrator: it briefs each member with pointers and
the files its part needs, never whole folders; members write their reports in the team's
own run directory; only the lead proposes edits to the notes, after an independent check of
the claims they carry. While the team works, the owning Current work entry names its goal
and run directory. The lead owns cluster submissions and follows the
[Slurm submission guidance](../../aitp-research/references/slurm.md). Submit a run
covered by the current authorization. If the job or its resource request falls
outside that scope, present the command and changed requirements before submitting.

For an investigation, follow the
[research team procedure](../../aitp-research/references/research-teams.md)
for model selection, reduced capacity and unavailable delegation. A solo
exception agreed with the researcher uses the same scientific dependencies.

## After the hand-off

When the other session reports back, integrate its result through memory as for any
other result, after checking it with [aitp-verify](../../aitp-verify/SKILL.md) when it is
consequential. A hand-off prompt is a working artifact; keep it in the topic only when
it will be reused.
