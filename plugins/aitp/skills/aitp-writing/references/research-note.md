# A living main note that carries the research

Use this when creating or substantively revising `research.md` or the established
main note. Its reader should recover the question, the reason for the present
answer, the live uncertainty and how work continues, without opening every
supporting file. Follow the user's language and format.

A main note has four parts, each with one job:

| Part | Its job |
| --- | --- |
| Opening | The question; the scope (the overall objective, the agreed stage when different, and binding constraints, one line each with a link); the current answer at its true strength, as a few findings each labelled with its kind and scope and linked to its explanation and evidence; the decisive reason or gap. About one screen, [readable in a minute](#make-the-opening-readable-in-a-minute). |
| Current work | The only maintained home of each live thread's continuation, as [described below](#current-work). |
| Scientific account | Setting, reasoning, decisive comparisons, objections and implications, under headings chosen for the physics. |
| Decisions and retained alternatives | Optional: binding choices with their scope, and earlier routes with their kind, what survives and when to reopen. |

The [living-note starter](../assets/research-topic.md) makes this concrete; it is an
adaptable draft, not a form to fill mechanically. A short note can be three paragraphs;
empty parts are omitted, never stubbed. The scientific prose still explains why the
current main line is worth following, how its branches contribute and which inference
could change the answer. A branch can remain useful without remaining a prerequisite,
and a completed question needs no invented next task.

## Choose an order for the scientific account

Start a new note from the [living-note starter](../assets/research-topic.md). For the
scientific account, these outlines suggest an order of explanation; they also help when
a paper or teaching document is requested:

| Kind of argument | Outline |
| --- | --- |
| One compact construction, comparison or obstruction | [Compact argument](../assets/research-letter.md) |
| Formal theory or conceptual learning | [Theory](../assets/research-theory.md) |
| Computation, method development or theory tested numerically | [Computational and mixed](../assets/research-computational.md) |

Choose the order of explanation for the situation, not a compulsory set of headings:

| Situation | Useful order |
| --- | --- |
| Formal theory | Physical question and candidate inputs; necessary conventions; results and their logical contributions; missing physical inference; useful earlier routes and continuation. Separate provenance from logical status. |
| Computational campaign | Question and acceptance boundary; operative method and implementation boundary; comparisons by observable or uncertainty; interpretation; next discriminating work. |
| Theory tested numerically | Model and conventions; meaning of each diagnostic; predictions beside their numerical tests; combined judgment; unresolved discrimination. |
| Learning | Connected questions, prerequisites at first use, representative calculations and the next conceptual difficulty. An agent's explanation does not establish learner understanding. |
| Bounded diagnostic or branch | Origin and relationship to the parent, then the appropriate order above. The child owns the detail; the parent retains its implication and limitation. |
| Parent of branches | Question and current answer; the argument, with each branch's result entering where it is used, as its implication and a link; what remains open and which branch decides it; a pointer entry in Current work for each live branch. |
| Deferred investigation | Usable result, unresolved issue, reason for deferral and condition for resumption. Old next steps are historical context. |
| Deliverable | Product, audience and intended argument; artifacts and sources; evidence and outstanding checks; reproduction instructions. Artifact completion and scientific verification differ. |

A new note may have only a question, setting, plausible routes and first useful
comparison. During active work, replace provisional answers as evidence arrives.
As work converges, consolidate repeated controls into the supported answer and
link detailed evidence. A paused note explains what would justify resumption;
a concluded note removes obsolete instructions without inventing next tasks.
The same structure serves all these states, without a later format conversion; a paused
thread's Current work entry states what would justify resuming it.
For learning, see how to [connect learning questions](../../aitp-memory/references/shared-knowledge.md#connect-learning-questions).
The [journal sources](journal-templates.md) explain the optional outlines.

For ordinary Markdown, use `$...$` for inline mathematics, including table cells,
and `$$...$$` for displays, unless the project's renderer specifies otherwise.
Keep figures near their interpretation with a caption and evidence link. A TeX
equation environment or cross-reference command needs a suitable renderer; do
not assume that copying it into Markdown reproduces a typeset article.
Use [citation conventions](citations.md) when numbering or referring to formulas,
figures and external notes; use [supporting-note writing](supporting-notes.md)
when a linked explanation needs its own development.

Scope the main note to the agreed research question, not the latest session's
task. A component test in a larger physical investigation normally belongs in
a linked method note. Promote its implication into the main argument if it
changes that investigation. Conversely, a deliberately scoped methodological
question can have a main note of its own. Do not silently shrink a broad project
to the one calculation that currently has a result.

## Focus the argument without making the research look finished

Use informative section titles and connected scientific prose. In the scientific
account, explain the difficulty, relevant background and why the question matters;
establish the answer, then interpret it. A reader should learn physics or a method
from this structure, not just recover a status report. Compress repetition and
routine detail rather than the logical steps needed to understand the claim; there
is no imposed journal length limit.

The opening states the question, the scope, the strongest supported answer and the
decisive limitation in about 150 to 250 words of rendered prose, roughly one screen,
without recounting experiments. When it would grow beyond that, omit a secondary claim,
never a claim's conditions, and move detail to Current work or the account. Write for
the returning first-year researcher: explain the decisive inference here and link
substantial background teaching. For a new topic, the opening may state a useful
question and a proposed route. Introduce the setting and assumptions in the account
when they become necessary, develop the decisive argument, and explain what remains
unresolved. A failed approach or conditional result can be the present answer. An early
opening can honestly summarize a question and partial understanding. Rename a results
section to describe a proposed approach, or omit it, when there are no results. Delete
empty headings and template prompts.
Do not manufacture a successful ending, measurements, proof or novelty.

Make the opening explain how imported inputs and work developed here support the
answer, and which connecting inference remains unestablished. Their provenance
and logical status are separate: a project derivation can remain conditional,
and a rederivation need not be a publication novelty. A section itinerary or a
list of completed checks does not express those relationships.

An opening that is a source inventory, test coverage, execution status or a task
list is an operational report, even if short. Continuation belongs in Current work
entries and execution in run reports. Explain instead what the model or method does,
why the calculation is discriminating, and what follows from it.
Keep the consequential evidence boundary in the scientific account: for example,
an analytic benchmark does not demonstrate that an implementation passes it.

## Make the opening readable in a minute

A returning reader should grasp the topic from the opening alone and follow its links for
depth. An opening written as a run of precise evidence boundaries is accurate but hard to
retell; the same content reads faster in this order:

1. **A figure, when the evidence already contains one that carries the central comparison.**
   Put it first, with a caption stating what it shows at its true strength: the sizes or
   parameters plotted, the reference values, and what still moves. Use a figure the evidence
   already has; a new one belongs to its own analysis, with its data and script.
2. **The question in a few lines**, naming the setting's landmarks (limits, exactly solvable
   points, the reference method), each linked to the passage that explains it.
3. **The answer so far**: one or two sentences, then three to six findings of one or two lines,
   each led by its kind and scope ("Numerical, L ≤ 20:", "Proved:", "Small systems, N = 6, 8:",
   "Conditional on the matching hypothesis:") and ending with links to the account section that
   explains it (the owner's section while the account has none for it) and to its evidence.
4. **What is open**: the decisive gap, linked to the note that owns it.
5. **The scope**, as described above, linked to the binding decisions.

Write each finding from its owner, not from a recollection of it. Open the branch opening,
evidence map or data that holds the claim, and keep its scope words: which parameters, which
sizes, which sector, saved data or a new calculation, finite size or a limit. A plain-language
sentence that drops them overstates, for example "the spectrum is chaotic across the parameter
range" when the owner reports GOE-like statistics only at one end of it. A sentence first
written to show tone or structure is not yet a claim; check it against its owner before it
enters the note.

A list of findings reads faster than the same words as prose, so such an opening may run past
the 150-to-250-word guide. Count everything the opening shows, the figure caption and the
findings included; at about twice the guide's upper end, some 500 words, move secondary findings
into the account, keeping each one's conditions, rather than shortening the conditions to fit.

Retain research information that a publication might omit: why a plausible route
failed, an objection that still matters, a conjecture's actual evidence, or why a
calculation would discriminate. Put it where it affects the reasoning; the chosen next
action lives only in the owning Current work entry. A short ending on open questions not
yet taken up is useful when these do not fit earlier; do not append a chronological
session diary. A completed question needs no invented open problem.

## Current work

List each thread that has a continuation in this note's scope, including paused and
dormant threads with their resume conditions; omit the section only when there is none.
An open scientific question with no agreed continuation stays in the account, where its
motivation is explained; it needs no entry.
Each entry conveys the thread; its principal disposition, with a short qualifier when
several things are true; the date of its last consequential change; the bounded frontier,
meaning what is known and what is unresolved, with its scope; the next discriminating action
or pending choice; and links to the evidence, the operative plan phase or the decision.
The default form, as Markdown source with synthetic content, puts the frontier and the
continuation on separate lines, so that each entry scans in any renderer:

```markdown
- **Reduced-method accuracy** — active · 2026-03-04
  - **Now:** the tested reduction is faster but changes the target energy by 0.04, outside
    the 0.01 tolerance; the full method remains the reference.
  - **Code** — `example/solver` · `fix/reduction` at `81d3a20` · [tested build](fixed-input-report.md#build)
  - **Next:** a less severe reduction under the same fixed-input control.
    [comparison](fixed-input-report.md#reduced-versus-reference) · [plan](plan/reduction/plan.md)
```

Include the [code pointer](../../aitp-memory/references/source-checkouts.md#connect-a-numerical-question-to-its-code)
only when the implementation matters. If the tested build differs from the
development tip, label each by role. Keep the tested revision with its evidence.
Run labels, archive inventories and criterion counts stay in the report that the entry links.
Equivalent prose or a table is acceptable when it carries the same information.

A thread owned by a branch or another topic gets a pointer entry: the owner link, what
it contributes here and its limiting condition.

```markdown
- **Mesh convergence → [screening branch](screening/research.md#current-work)** —
  supplies the interaction used in the comparison section; its 4×4 value is not yet
  shown to be converged.
```

The parent never copies the owner's next action, job state or run count, so changing that
next step edits the owner only.

Dispositions are prompts, not a closed set: `active`, `proposed`, `waiting on analysis`,
`waiting on integration`, `waiting on the researcher`, `waiting on run`, `waiting on input`,
`paused` (why), `dormant` (resume condition), `concluded`. A `waiting on the researcher` entry
names the question and its lettered options (`A — …; B — …`), marking the recommended one, so
that it can be answered from the entry alone. Remove a concluded entry once its
result, disposition and evidence route are integrated into the account. The date records
the last consequential change: it shows age, not verification or scheduler freshness. When
the date is unknown, write "change date unrecorded"; never substitute the date of a
reorganization.

When evidence exists but is not yet interpreted, or a checked branch result is not yet folded
upstream, the owning entry says `waiting on analysis` or `waiting on integration`. Any claim
that the unreconciled evidence may change carries a brief qualification beside it, naming that
evidence, until integration happens.

The thread owns scientific continuation: what is unresolved and what would discriminate. A
[plan](../../aitp-memory/references/plans.md) owns the sequencing of an agreed stage, and the
entry points to its operative phase. A run report owns execution and observations.

When using the question-owned `plan/` and `archive/` convention, Current work links open
stage plans. Explain a closed stage's qualified result in the scientific account where
it supports or changes the argument, with a link to its archived account or existing
result owner. These are the main note's live and established sides; they need no parallel
status table or exhaustive list of completed tasks. Update them when the question,
frontier, outcome or chosen route changes, rather than on every intermediate edit. Follow
the [stage lifecycle](../../aitp-memory/references/plans.md#keep-the-plan-current-then-retire-it)
for partial results, pauses, retirement and link repair. A result's archive location is
not evidence that the parent question has been solved.

## Decisions and retained alternatives

Keep a researcher's choice where it constrains work: a binding constraint appears in the
opening or beside the affected entry, with one authoritative statement of its rationale.
Programmes benefit from a short list:

- **Binding choices**: the choice, the scope it binds and, when recorded, the date, who
  decided (with their words when short) and a rationale link. For example: `2026-03-01 ·
  keep the full method as the reference · comparisons in this topic, not production
  elsewhere · researcher ("keep the full method as the reference for now") · [rationale]`.
- **Retained alternatives**: the route; its kind (failed under stated conditions, refuted,
  refocused, deferred, completed control, declined by the researcher, superseded); what
  survives; and, when known, a reopening condition.

"Not recorded" is a valid value for who decided and for the reopening condition; never
invent a reason. Small notes keep these in prose where the argument uses them.

## Decide what stays in the main note

Judge the main note by whether its intended reader can explain the overall
question, the decisive reasoning, the supported answer and the remaining gap.
It need not prove every supporting theorem, but it must explain what an imported
result says, why it applies here and what follows from it. A definition list or
a link cannot carry the missing central inference. A section that is only a pointer
into a supporting note fails the same test: state its result, the key equation or
number with its condition, and the mechanism in a few sentences, then link the full
argument. Keep assumptions next to the
conclusions that need them, including in the opening and discussion.

For a learning topic, the main note may begin with a small synthesis of the
question and partial understanding. Follow [learning from sources](learning.md)
for the current reading passage and its depth. Let supporting explanations grow
around specific difficulties, then integrate the connections they establish.
Do not make the main note look comprehensive by stating advanced connections
whose explanations are still missing. Preserve the whole topic's open scope
without pretending all its branches have already been learned or derived.

| Keep in the main argument | Link to supporting material when substantial |
| --- | --- |
| Definitions and conventions needed for the central claim | Extended background, literature reading and shared concept explanations |
| Decisive proof step, equation or physical mechanism | Full algebra, subsidiary lemmas and alternative derivations |
| Observable, approximation, decisive comparison and its uncertainty | Input decks, code, complete scans, run reports and analysis scripts |
| Result and conditions of a useful failed route | The sequence of attempts and detailed failure diagnosis |
| A consequential conjecture, what supports it, and what is missing | Exploratory calculations and candidate constructions |

This separation is about relevance to the argument. If a technical detail is the
reason the result holds, keep enough of it in the main text. If removing a passage
would make a future reader repeat a known mistake, retain its implication and a
source link. Link captions or nearby analysis to the data and script behind a
figure; show a figure in the main note when it carries the central comparison.
The README continues to explain locations, not duplicate the scientific account.

A main note has a soft size budget to expose repeated additions: an opening of about
30 lines, about 7 Current work entries of a few lines each, and about 400 lines in all.
These are diagnostic signals, not errors or fixed limits. Inspect repetition and finished
sections with independent supporting roles, leaving each result, decisive condition,
implication and link at its point of use. Do not split a central derivation, omit a live
thread or drop qualifications just to meet the budget. Keep stage-owned design and
argument under the [plan/archive lifecycle](../../aitp-memory/references/plans.md).
Memory's [consolidation pass](../../aitp-memory/references/tidy.md#the-consolidation-pass)
proposes and stages a substantial reorganization, with the researcher's agreement and
independent preservation review before live application.

Keep useful side investigations visible through their relationship to the main
question, even before they produce results. For an agreed independent branch,
link its `research.md` beside the question it serves and say whether it is a
prerequisite, an alternative or an independent spin-off, and what result would
matter to the main argument. Its main note links back. The nearest README maps
the branch folder; detailed derivations stay with their own question. Use
[side-investigation guidance](supporting-notes.md#follow-a-side-investigation)
without forcing every short diagnostic into a new research question. When a parent lists
several branches together, group them by the sub-question each answers, one entry per branch
giving what it answers here and its limit.
Keep one primary account of each branch's detailed argument. The parent retains
its implication and limiting condition, and the child explains its purpose and
dependencies. Memory's [topic-tree checks](../../aitp-memory/SKILL.md#keep-the-topic-tree-clear)
keep this division as the branches develop. Directory nesting describes a working home, not every scientific
relationship; a branch may depend on a sibling topic through an ordinary link.

For formal work, keep the hypotheses and central construction or obstruction
visible; distinguish a proved statement from a candidate physical interpretation.
For numerical work, keep the setting, observable, controls and supported accuracy
visible; a successful run is not a convergence result. In mixed work, state which
analytic assertion the finite test probes and what it cannot establish.

When consolidating an older argument, keep the assumption beside the step
that uses it. Link the derivation and explain what connects its object to the
physical claim. If that connection changes, [trace affected uses](../../aitp-memory/references/topic-tree.md#trace-a-changed-claim)
and revise only what follows differently. Keep the surviving result, the
reason for the correction and the open inference visible in the same account.
A conditional calculation can be complete while its physical application is open.

## Write failure, uncertainty and evidence precisely

A useful failure explains which route was tried, why it was plausible, and what
specifically obstructed it under the stated conditions. Keep the explanation as
short as the logic allows; do not generalize failure of one ansatz into a no-go
theorem. If later work repairs the route, revise its status and preserve the
earlier limitation where it still teaches something.

Introduce an unproved statement as a conjecture or working hypothesis where it
appears. Give its motivation or evidence and identify the missing proof, control
or counterexample check. A guess without supporting evidence can be recorded as
an idea to investigate, without promotion through polished prose. Literature
claims, derivations and numerical observations should remain distinguishable in
ordinary sentences rather than a mandatory metadata scheme.

For example, agreement between two numerical implementations can support a
regression claim while leaving basis or finite-size convergence unresolved.
Keep that distinction in the main text; move the full comparison table and
commands to supporting evidence. A shorter rewrite must not turn agreement into
a claim of physical convergence.

## Add, move and remove material without losing the thread

Before adding text, identify the question answered and the existing passage whose
meaning changes. Use the current argument recovered by `aitp-memory` for this operation;
replace that account first, then inspect its dependent uses, opening and ending.

| What happened | Where the change belongs |
| --- | --- |
| Useful detail; main answer remains accurate | Extend the supporting explanation or artifact. Leave an accurate main passage unchanged when its existing link already reaches the owning explanation; add a link only to repair a real discovery gap. |
| Better measurement of the same quantity | Replace the current comparison value or row, with conditions and evidence; keep the old measurement in its report. |
| First consequential value arrives during a poll | Replace the provisional entry or add the first result at its substantive location, retaining its provisional scope. Do not wait for completion. |
| A thread's next step or disposition changes | Its Current work entry in the owning note, with the new date. A parent pointer changes only if the thread's contribution or limiting condition changed. |
| Evidence exists but is not yet interpreted, or a checked branch result is not yet folded upstream | The owning entry says `waiting on analysis` or `waiting on integration`; a claim it may change carries a brief qualification naming that evidence. |
| A result resolves a live question | Rewrite that answer and affected opening, discussion and conclusion; remove the resolved Current work entry once integrated. |
| Assumption or interpretation corrected | Correct the primary account and affected maintained uses. Explain what survives and why the rejected inference fails. |
| Useful failure or consequential route change | Keep the restriction beside its argument. For a route change, retain its rationale, surviving result, changed relevance and reopening condition, as a retained alternative with its kind; link the diagnosis. |
| The researcher chooses, declines or delegates | A binding choice with its scope and rationale link; the constraint stays visible where work uses it. |
| Independent question agreed | Establish or reuse its main note, explain both directions of the relationship and update the nearest folder map. |
| A seed agreed as a branch or topic | Build its home: folder, `research.md`, links in both directions and the folder map. Replace the seed with a link to the new note. |
| An outcome of a discussion with no topic: a concept, derivation, connection or idea | As memory's [discussion outcomes](../../aitp-memory/SKILL.md#where-discussion-outcomes-land) describe: the shared collection, a `notes/` derivation beside the root, one connection note linked from both topics, or a seed. |
| A topic's role, a direction, an important connection or an agreed next choice changed | The affected [root](../../aitp-memory/SKILL.md#the-backbone-at-each-level) passage states the implication; the topic keeps its evidence. |
| A detailed phased plan | A separate [plan](../../aitp-memory/references/plans.md) linked from the owning Current work entry; the main note does not copy its phases. |
| Run starts, finishes or changes state without a scientific result | Keep the job identity and useful operational detail in the run report. Update the owning Current work entry if its next action changes, for example from waiting for output to analysing it. |
| Infrastructure failure without scientific content (node failure, quota, retry) | Keep the diagnosis in the run report. If the failure blocks the researcher's next decision, update the thread's disposition and link the report. |
| An identifier determines what was evaluated (source commit, input hash) | Beside the result it qualifies, or in the linked report. |
| A passage outgrows a few paragraphs | Reconsider it against the branching criterion: a supporting note when it has an independent role, a branch when its reasoning, evidence and continuation can be maintained independently. A central derivation may stay in the account. |
| Paper planning, article theme or figure selection | The manuscript folder, linked from the account. |
| Unchanged status or explanation | Answer without writing when the account is usable. |
| Completed stage still appears as future work | Repair its heading, instructions and continuation together; preserve the historical plan. |
| Wording or ordering only | Edit the prose; no additional change record. |

When replacing a pending comparison or integrating its first provisional value,
retain the decisive result, acceptance condition, implication and evidence link.
State which inputs or settings were held fixed; keep their full values and
operational setup in the report, even when the pending main passage already
listed them. Retain a particular setting in the main text when it explains the
inference or its limit. Full setup, individual repeats and ancillary diagnostics
remain in their existing report or analysis.

The [worked edits](worked-note-edits.md) show actual replacements, their
supporting destinations and affected uses. A correction search includes incoming
links and claim terminology or aliases; inspect real dependencies and name known
uses outside the completed scope. See [corrections](supporting-notes.md#correct-claims-and-keep-earlier-routes-findable).

For a substantial restructure, freeze private copies of the source and receiving notes,
navigation, relevant index entries and incoming references. Under
[version history](../../aitp-memory/references/version-history.md), an authorized checkpoint
that captures these files' current contents can supply that frozen copy and comparison
baseline. Preserve any relevant uncommitted edits it does not capture separately; a rollback
must not discard later work. Inventory what must survive:
the question, scope and authorizations, threads and their owners, equations, hypotheses,
units, model and source identities, negative results, proposals and missing evidence.
Reconcile existing content in receiving files before inserting anything. Give useful
detail its primary home before shortening the main note; retain the result, decisive
condition, implication and precise link. Give every removed passage, and every passage a
preservation check matches only approximately, an explicit disposition: retained, moved,
consolidated or superseded, with its destination or replacement. Repair outgoing
relative links and maintained incoming references, including knowledge rows. Preserve
old fragments at meaningful forwarding passages so historical links still reach an
explanation, adding explicit anchors only for renamed, renumbered, moved or removed
headings because an unchanged heading already keeps its fragment. Keep original outputs
and editions. Do not create wrapper notes merely to hold links or split to meet a size
target.

Review preservation and meaning separately before applying anything: check
destinations, anchors, links and unchanged evidence; then read the resulting argument
and retrieve representative supporting results. The shortened note must still explain
what follows, why, under what conditions, and where the evidence lives. A preservation
script can find omitted sentences, numbers and links; it cannot certify that meaning was
conserved. Before live application, an independent reader, such as the
[AITP reviewer](../../../agents/aitp-reviewer.md), compares the complete baseline and
prepared accounts against the inventory; judge its findings as
[aitp-verify](../../aitp-verify/SKILL.md#assess-another-models-review) describes.

Compare the captured baseline, prepared revision and latest files before applying.
Carry concurrent edits into their new destinations, including edits inside moved
passages; a conflict-free text merge does not prove scientific consistency. A quiet
note requires a fresh comparison, not an old modification time. For a live shared
note, prepare the revision first and apply through an agreed pause of editing
sessions, covering affected support and index files too; reread and merge the
latest versions during that handoff, and recheck the final files before writers
resume. Announce changed destinations, and keep a rollback route that preserves
intervening edits. Without that handoff, retain the prepared revision and identify
what awaits application. These requirements belong to substantial restructuring; they
are not a recurring approval requirement for ordinary edits. Reorganization authorizes
no deletion of original assets, execution of historical plans or publication.

## Adapt an existing note during use

For memory's [on-use repair](../../aitp-memory/SKILL.md#repair-an-outdated-main-note-during-use),
identify what a reader cannot reconstruct from the current account. Different
headings, an old date or a newer Skill are not by themselves a defect. Retain the
established language, scope, format and asset locations. Start from the complete
argument and its evidence, not an empty template.

Make the smallest coherent revision that restores the question, supported answer,
decisive conditions, relationships and continuation. A larger rewrite is appropriate
when local patches would leave contradictory claims or an update queue. Reconcile
the opening and ending with the actual current evidence. Keep why an earlier route
changed and what remains usable; do not replace the only complete derivation with
a summary. If substantial detail needs another home, preserve it there and repair
its links before shortening the main text. Original outputs and historical editions
remain evidence of their original setting.

When a completed stage replaces an active plan, inspect its nearby heading,
future-tense instructions, Current work entries and later next-step passages together.
Time-scope useful execution rules as historical conditions and replace completed
prerequisites with the actual remaining inference. A new heading alone does not
repair an old instruction to run the finished stage. If a linked artifact is
unavailable only in a reduced copy or the current access scope, keep the durable
note's original link and explain the verification limit in the reply; change the
note only after establishing that the authoritative asset or claim has changed.
Check the linked supporting notes whose live conclusion or next-step wording
depends on this changed stage. Correct those maintained passages without turning
a dated report into a current-status page or recursively auditing every file.
If the repair renames a heading, preserve its old fragment as an explicit anchor
beside the new heading unless a topic-wide Markdown search confirms that every
incoming link, including links in archived run records, has been updated. A
search limited to the main note or the first-level README cannot establish this.

State missing reasoning as missing, and old job states as dated observations.
Reorganization cannot create a proof, a new execution, learner understanding or
physical validation. Correct only affected maintained uses within the task's scope;
separate manuscripts and lectures keep their existing update boundaries.

Read the revised argument on its own and follow affected links. If it now carries
the needed meaning, stop: a repeated request with unchanged evidence should not
produce another rewrite, parallel summary or compliance record. Explain the useful
repair alongside the requested result and link the note without adding a new log.
