---
name: aitp-memory
description: Start AITP research work and substantive physics discussions here. Runs the research cycle around research.md, the backbone at every level (root, topic and branch) - recover the context, decide what the task settles, use the skills it needs, keep outcomes in their homes and reachable, and close with the warranted next move. Also answers research-status questions and resumes the authorized research task on "continue".
---

# The research backbone and the research cycle

## What this memory is for

`research.md` is the researcher's long-term memory and the backbone of the research:
a living account of the question at each level (root, topic, branch). Help the
researcher make the whole research clear so a returning reader — human or agent — can
recover the current answer at its true strength with its conditions, the reasoning
and evidence behind it, failed routes and their reasons, decisions and who made them,
and unresolved objections. Leave code, outputs, job states and version history to
their own files and link them. Convergence can be a qualified result, a precise
failure, or a better question; never force success or erase uncertainty.

The other skills grow the backbone:
[aitp-human-learning](../aitp-human-learning/SKILL.md) for study and conceptual
difficulty, [aitp-human-brainstorming](../aitp-human-brainstorming/SKILL.md) for the
researcher's choices, [aitp-research](../aitp-research/SKILL.md) for investigation,
synthesis and computation, [aitp-verify](../aitp-verify/SKILL.md) for checking claims,
[aitp-writing](../aitp-writing/SKILL.md) for notes, papers and PDFs,
[aitp-distill](../aitp-distill/SKILL.md) for reusable methods, and
[aitp-cloud-storage](../aitp-cloud-storage/SKILL.md) for cross-machine work, backups and selective recovery.

For cross-model collaboration when a second model can test a consequential step or
offload bounded work, choose the available host. In Codex with Computer Use, use
[aitp-gemini-collaboration](../aitp-gemini-collaboration/SKILL.md) to check a step
or recast an explanation in Gemini. In Google Antigravity with a local Codex CLI, use
[aitp-codex-collaboration](../aitp-codex-collaboration/SKILL.md) to delegate
independent derivation checks, adversarial formula reviews and bounded coding or
numerical work to Codex in the background while keeping note ownership in the lead
session.

## The research cycle

Start research work and substantive physics discussions here; a skill opened directly
applies the same cycle. Within an ongoing task, reuse the context already recovered.

Use the existing research folder by default (**Local**). No Git, manifest,
cloud account or backup prompt is required. Follow an agreed **Hybrid**
or **Cloud** workflow only for the relevant scope. A local-only instruction
takes priority. See [workspace modes](references/workspace-modes.md) for
directory choices, switching machines and testing recovery. A change of host
alone never authorizes synchronization or cleanup.

In Codex Cloud or Antigravity Remote with an attached repository, use the
[remote workspace guide](references/antigravity-remote.md) on first use.
Start from the attached checkout even when a local installation, submodule or
Drive connection is absent.

1. Recover the request, existing agreement and relevant backbone note; without a topic,
   start from the root without creating one.
   Only at first writable workspace use with no setup decision,
   consult [aitp-initial](../aitp-initial/SKILL.md). Skip setup for lookups,
   read-only tasks and workers. Reuse a recorded choice, including deferral,
   without loading setup again. Resolve later changes in the owning workflow.
2. Read what the operation needs: opening and Current work for recall or status; the
   changed passage and its users for a local update; the whole affected account before
   a reinterpretation or restructuring; plus the parent passage for branch work and
   the knowledge index once for theory or study. For a source-based question
   or a concept shared across topics, follow the workspace's existing
   [reading and citation links](references/zotero-obsidian.md) even when
   the researcher names no app. Reuse current lookups. Use local evidence when it
   suffices. For a requested remote check or missing dependency in scope
   under a shared storage agreement, follow [when to use Google Drive](../aitp-cloud-storage/SKILL.md#when-to-use-google-drive).
3. Explain what the task should settle; surface unresolved consequential algorithm or
   material method choices before dependent edits or runs using
   [human brainstorming](../aitp-human-brainstorming/SKILL.md). Handle routine local
   checks directly; for an investigation, assign work and independent review via
   [research teams](../aitp-research/references/research-teams.md).
4. Read, reason, synthesize or experiment; use [verification](../aitp-verify/SKILL.md)
   before relying on new, changed or disputed consequential claims, reusing checks
   that still apply.
   When an AITP omission or unnecessary step causes avoidable work that could
   recur, use [aitp-improve](../aitp-improve/SKILL.md) while the example is fresh.
   When the user and host allow dispatch, the research lead starts a separate
   maintenance session automatically and continues research. Keep read-only
   tasks read-only. Maintenance sessions never redispatch.
5. At a natural pause or handoff, apply the [write decision](#timing-and-recovery) to
   the result and any demonstrated reusable method. Retain durable outcomes in their
   primary homes and repair affected uses within scope; read-only work makes no edits.
   For a shared milestone or handoff covered by an agreement, apply the
   [checkpoint rules](../aitp-cloud-storage/SKILL.md#when-to-publish-a-research-checkpoint).
   Only for covered files check [backup coverage](../aitp-cloud-storage/SKILL.md#when-to-use-google-drive)
   and surface gaps even if the note is unchanged.
   When the record must stand on its own, run
   [independent process review](#independent-process-review).
6. Close with the supported answer and warranted next move: do authorized routine work,
   propose consequential choices, and retain agreed directions in the backbone.

When the researcher wants to learn or review each scientific inference as
work proceeds, [teach the step as it happens](../aitp-human-learning/SKILL.md#teach-a-research-step-as-it-happens).
Recover the latest scope of autonomy, reserved reviews and requested
[dependency view](../aitp-human-learning/SKILL.md#show-dependencies-and-delegated-decisions)
before continuing. A newer delegation supersedes only the restrictions it
changes. Keep scientific support separate from permission to act.

The cycle repeats when evidence changes the question; select guidance for an unmet
need, not every linked skill. Explain an intended consequential change before making
it, without turning every explanation into a permission prompt; routine operations
within an agreed route proceed without announcement. Report completed integration,
not an intention to save later.

## The shape of a main note

A topic or branch note has four parts (see
[main-note structure](../aitp-writing/references/research-note.md) and its
[starter](../aitp-writing/assets/research-topic.md)): an **opening** (~1 screen:
question, scope/constraints, current answer at true strength, decisive gap);
**Current work** (the sole home of each live thread's continuation); a **scientific
account** whose headings follow the physics; and, when useful, **decisions and
retained alternatives**. A topic may also keep a `story.md` revised at milestones
([the story](../aitp-writing/references/story.md)). Notes past their soft
[size budget](../aitp-writing/references/research-note.md#decide-what-stays-in-the-main-note)
get an offer of a [consolidation pass](references/tidy.md#the-consolidation-pass).

Put an observation where it was produced, its interpretation where the question is
answered, its consequence where another argument uses it, and a next action only with
the owning thread. A branch appears in its parent as a pointer (contribution and
limiting condition, never its next action or job state). Qualifications outrank
compactness: omit a secondary claim rather than dropping a claim's conditions. For
staged work, follow [plans](references/plans.md).

## Read when

| When the task involves | Read |
| --- | --- |
| The root note, a seed, or a discussion outcome without a topic | [The backbone](#the-backbone-at-each-level), [discussion outcomes](#where-discussion-outcomes-land) and [backbone guide](references/backbone.md) |
| An agreed new topic, or scattered material that needs a home | [Starting or organizing a topic](references/starting-a-topic.md) |
| Whole-note recovery, Atlas context, side investigations, integration, evidence checks or handoff details | [Editing, recovery and handoff details](references/editing-and-recovery.md) |
| Where a script, figure, input or output belongs | [Asset placement and links](references/local-assets.md) |
| A whole-topic check, or moving several files inside a topic | [Checks and moves](references/checks-and-moves.md) |
| A flagged note link, or the researcher says "tidy" | [Reply check](references/tidy.md) |
| Source trees, builds, environments, tests and runs | [Numerical assets](references/numerical-assets.md) |
| Another machine, Google Drive, backup, missing raw data, new heavy evidence or partial checkout | [When to check, fetch or store](../aitp-cloud-storage/SKILL.md#when-to-use-google-drive) and [evidence states](references/cloud-storage.md) |
| Shared concepts, source readings or a pointer row for a result | [Shared knowledge](references/shared-knowledge.md) |
| Connecting a literature library to notes or viewing a research workspace in Obsidian | [Optional Zotero and Obsidian example](references/zotero-obsidian.md) |
| Where a new result, failure or correction goes | The [placement table](../aitp-writing/references/research-note.md#add-move-and-remove-material-without-losing-the-thread) |
| Notes under Git: checkpoints or earlier versions | [Version history](references/version-history.md) |
| A note with a parent or branches | [Keeping the topic tree clear](#keep-the-topic-tree-clear) and [topic-tree guide](references/topic-tree.md) |
| Planning a stage of work | [Plans](references/plans.md) |
| Handing work to another session or model, or parallel work | [Hand-offs and parallel work](references/handoffs.md) |
| Handoff, material gaps after compaction, outside reliance on recent edits, or cross-session audit | [Independent process review](#independent-process-review) and [process review procedure](references/process-review.md) |
| Asking the researcher and writing decisions | [Brainstorming's moments](../aitp-human-brainstorming/SKILL.md#decide-whether-a-human-answer-is-needed) and [request format](../aitp-human-brainstorming/SKILL.md#make-the-question-answerable) |
| An independent reader check (claim, story, or Skill trial) | The [independent reader](../../agents/aitp-reader.md) |
| Where things stand, history, connections, or a bare "continue" | [Status, history and continuation](references/status-and-continuation.md) |

## The backbone at each level

The root owns directions, cross-topic implications, seeds and standing agreements; a
topic or branch owns its question, argument, answer, limits and continuation; README
maps locations. Top-level topics and the root link both ways. Every retained result
or useful route needs one primary home and a meaningful path to its supporting
derivation, sources or numerical assets (a directory link shows location, not support).
See [the backbone guide](references/backbone.md#the-backbone-at-each-level).

## Where discussion outcomes land

A discussion needs no new topic. Retain a useful explanation in the existing source
reading or shared collection, a derivation in its owning note, a connection once with
links from its uses, and an uncommitted idea as a seed. Research results enter shared
knowledge as provisional question-named pointers; an atom waits for researcher
confirmation. Ordinary clarification already covered by the notes needs no write.
See [discussion outcomes and seed promotion](references/backbone.md#where-discussion-outcomes-land).

## Locate the main note, then establish the current task

Used before topic-specific derivation, coding, analysis or substantial writing (reusing
context within an ongoing task). Locate the designated `research.md` (or established
TeX main note) via the working folder and README links:

- **Existing note:** recover what the request needs; apply
  [on-use repair](#repair-an-outdated-main-note-during-use) when a material gap blocks
  recovery; read the complete argument before substantive revision.
- **No note, agreed persistent topic or consolidation:** use
  [starting or organizing a topic](references/starting-a-topic.md).
- **Discussion without a topic:** locate the root and place durable outcomes as
  [above](#where-discussion-outcomes-land); never invent a topic just to have one.

State briefly what this session should settle. For Atlas context blocks, host goals,
side investigations and whole-note reading depth, read
[editing and recovery details](references/editing-and-recovery.md).

When the question is “where is the actual file?”, follow the producing report
to its script, inputs and outputs. If a note search misses it, search filenames
in the relevant workspace including permitted ignored outputs. Check the
candidate against the run and revision. A path in a note, a local file and
a [remote declaration](references/cloud-storage.md) support different answers.
State the search scope if unresolved. Do not reconstruct an input from memory.

## Repair an outdated main note during use

When an encountered note's organization obscures the supported answer, decisive
conditions, evidence, consequential history or continuation, repair it within the
current editing scope without waiting for a separate maintenance request — judging
actual meaning rather than template headings or Skill versions, and respecting
read-only scope. See [on-use repair details](references/editing-and-recovery.md#on-use-repair-details).

## Keep the topic tree clear

Before branch work, read the parent's opening and using passage; before parent work,
read relevant branches' openings. The child owns its evidence, continuation and
upstream purpose; the parent retains the branch's answer, decisive limitation,
implication, link and a pointer entry in Current work (never copying the child's next
action or job state). When the branch's answer, limitation or contribution changes,
revise child and affected parent passages together; a changed next step updates only
the child's Current work. See [the topic-tree guide](references/topic-tree.md).

## Close the task visibly

At a milestone, stalled inference or before a substantial increase in effort, explain
in a few lines what evidence changed, what still separates it from the original
question, and what success on the current route would settle, linking the owning
passage and decisive evidence.

| Signal in the work or discussion | Warranted response within the existing agreement | Propose instead when |
| --- | --- | --- |
| A disputed step, incompatible claims or delicate limit | Inspect premises and conventions; check the smallest discriminating case with [aitp-verify](../aitp-verify/SKILL.md) | Resolving it requires a different problem or independent investigation |
| Competing mechanisms predict different behaviour | Design and run the benchmark when computation and resources are covered | Needs an expensive campaign, installation or cluster submission outside agreement |
| A mismatch or suspiciously easy pass | Trace inputs and baseline, diagnose, repair and validate | Repair changes the intended equation, protected reference or acceptance boundary |
| A reusable explanation or demonstrated operation | Improve coverage, add provisional pointer, or use [aitp-distill](../aitp-distill/SKILL.md) | Confirming a research result, promoting an atom, installing or publishing |
| A new connection, growing side question or prerequisites | Ask what success would establish; record a seed or organize existing work | Opening a new investigation or changing priorities |
| A changed implication or materially stale argument | Repair primary account and affected parent/root uses | Read-only task, or safe integration cannot preserve concurrent edits |

Routine derivations, local diagnostics, authorized implementation and ordinary
placement proceed without repeated permission; new independent investigations,
material route changes, expensive campaigns, installations, submissions or
publications outside agreement require a concrete proposal. Keep general rules in
AITP Skills and only local paths, preferences and exceptions in workspace files
(see [authorization boundaries](references/editing-and-recovery.md#authorization-boundaries-and-workspace-instructions)).

A status-only request is answered from existing records with no edits; a bare
"continue" resumes the unfinished authorized task
([status and continuation](references/status-and-continuation.md)).

## Timing and recovery

At task finish or handoff, decide whether the outcome changes durable understanding
or repairs a material gap (never an automatic end-of-turn write):

- **No durable change and no material defect:** reply without editing memory.
- **Useful supporting detail, main account still accurate:** update the detailed note
  or artifact only.
- **First consequential result, changed conclusion, assumption, failed route or next
  decision:** revise affected main-note passages and owning Current work together and
  link supporting evidence (including provisional results).
- **Branch answer, limitation or contribution changed:** also revise the parent's
  using passage and opening when needed.
- **Materially broken encountered note:** perform
  [on-use repair](#repair-an-outdated-main-note-during-use).

Before closing substantive edits, integrate into the argument (never appending
session logs), verify changed evidence routes, and follow
[editing, recovery and handoff details](references/editing-and-recovery.md) for
concurrent edits, polling updates, handoffs and transferable learning.

## Independent process review

The read-only [AITP reviewer](../../agents/aitp-reviewer.md) audits whether the
record is faithful (complete, sound, preserved, coherent) from the session log and
files alone, without your summary. Run it when the record must stand on its own:

| Signal | Why the record must be faithful now |
| --- | --- |
| Handoff, session end or delegation | The next reader will not have this conversation |
| A consequential gap after compaction | A research change may be missing or later evidence calls an earlier check into question |
| Outside reliance on a recent change (submission, manuscript, decision) | An error would leave the session |
| Researcher requests a session or cross-session review | Audits uncovered gaps or cross-session contradictions |

After compaction recover the active question, scope and unfinished work first.
Routine recovery alone needs no independent review. Substantial main-note
restructuring still waits for its independent preservation review.
Follow [the process review procedure](references/process-review.md) for host-specific
log paths (Antigravity and Codex), cross-session reviews, and assessing and
applying findings.
