---
name: aitp-writing
description: Write and revise physics research notes, expand lecture derivations for a learner, and develop clear arguments with linked evidence. Runs inside aitp-memory's research cycle. Produce or revise a LaTeX manuscript or PDF only when requested.
---

# Write the scientific argument

Make the question, reasoning and supported answer intelligible to the intended
reader. Introduce objects through a concrete need, use a small example that retains
the difficulty, unfold the central argument, and place qualifications where they
matter. These are structural choices, not imitation of an author's phrasing; this
Skill developed them from the former `witten-style-theory-note`. When the researcher
has chosen authors to learn from, use [exemplar authors](../aitp-research/references/exemplar-authors.md)
to read a passage that does the same job as the one being written. A choice recorded
in the request or workspace remains active across sessions: recover it rather than
requiring the author to be named again. For a substantial new argument or reorganization,
use that author's organization record and at least one matching original passage;
reuse a passage already read for the same purpose. Routine wording edits need no new
exemplar read.
It also incorporates `computational-physics-note` for implementation, calculation
settings and benchmark exposition; neither former Skill is a dependency. This skill works
inside [memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle); opened
directly, apply that cycle and reuse context already recovered.

## Read when

| When the task involves | Read |
| --- | --- |
| Creating or substantially revising a Markdown note | [Markdown readability](references/markdown-readability.md) |
| A research note or supporting note | [Main-note writing](references/research-note.md); [supporting notes](references/supporting-notes.md) |
| A stage summary, selected deliverable or change of direction | [Retaining findings and decisions](../aitp-memory/references/research-history.md#keep-the-useful-result-of-a-stage) |
| A construction, theorem or delicate derivation | [Formal theory](references/formal-theory.md) |
| Data, algorithms or finite numerical tests | [Computational and mixed work](references/computational-and-mixed.md) |
| A requested paper, TeX or PDF | [Manuscript handling](references/manuscripts.md), [journal templates](references/journal-templates.md) and the [JHEP starter](assets/jheppub-note-template.tex) |
| Designing or reorganizing a substantive manuscript | [Scientific argument design](references/manuscripts.md#scientific-argument-design), before polishing |
| Planning a paper from research notes: thesis, claim–evidence audit, section and equation plan, opening and ending | The [paper plan](references/paper-design.md), then the [venue strategies](references/venue-strategies.md) for its readership |
| Reviewing a draft's exposition, or writing a referee-style report | [Exposition review](references/exposition-review.md), with [worked paper edits](references/worked-paper-edits.md) |
| A derivation or proof that needs its own note | The [derivation starter](assets/derivation-note.md), scaled to the difficulty |
| Equation numbers, citations and links across files | [Citation conventions](references/citations.md) |
| A written explanation for a learner | [Learning from sources](references/learning.md) |
| Outlining a paper, when the researcher has chosen authors to learn from | That author's organization record, through [exemplar authors](../aitp-research/references/exemplar-authors.md#study-how-the-author-organizes-a-paper) |
| A field's methods | Its [domain methods](../aitp-research/SKILL.md#domain-methods): conventions and standard sources |
| GW/RPA/LibRPA theory or article organization using Ren-based conventions | The [GW/RPA writing and notation methods](../aitp-research/methods/librpa/README.md#methods), preserving the target's existing notation and exemplar choices |
| Placing or correcting material in notes | [Worked note edits](references/worked-note-edits.md) |
| Making or presenting a figure | [Figures and their evidence](references/computational-and-mixed.md#figures-and-their-underlying-evidence) |
| A requested review, or new, changed or disputed consequential claims in the document | [aitp-verify](../aitp-verify/SKILL.md), reusing checks that still apply |

## Choose the task and the reader

Choose the purpose before the format: a research synthesis, a learning explanation,
or a paper for a specialist audience. During research, write or revise the working
note and its supporting explanations. Use
[aitp-human-learning](../aitp-human-learning/SKILL.md) when learning needs interaction
or adaptation to a conceptual difficulty; [learning from sources](references/learning.md)
guides the explanation itself. Reuse the stated audience and deliver a requested
complete artifact without a compulsory interview. For user-requested TeX/PDF or paper
work, also use [manuscript handling](references/manuscripts.md). A JHEP layout does
not change a teaching document into an expert paper. A meaningful note update or
completed result does not itself request manuscript production; keep that guide
unloaded during ordinary note work.

Use the requested artifact and existing project conventions. A conceptual
conversation needs an explanation of the disputed step, not a new manuscript.
A research note can remain exploratory or end with a useful obstruction.
A paper needs a coherent supported result, which may itself be negative or
conditional. A teaching note should distinguish reviewed material from new work.
An ordinary follow-up needs no new outline or full rewrite when the existing
account is usable. If use exposes a material gap, follow memory's
[on-use repair](../aitp-memory/SKILL.md#repair-an-outdated-main-note-during-use)
within the current editing scope; no separate rewrite request is needed.
Use [adapting an existing note](references/research-note.md#adapt-an-existing-note-during-use)
for that revision, including when the scientific results themselves are unchanged.

For a first AITP main note or a substantive revision, first use
[aitp-memory](../aitp-memory/SKILL.md) to locate the note, clarify the current task and
understand its complete argument. Reuse that understanding when current; do not restart
the reading cycle. Apply [main-note writing](references/research-note.md). Start a new
note from the [living-note starter](assets/research-topic.md): an opening of about one
screen, Current work for live threads, the scientific account and, when useful,
decisions and retained alternatives. For the account's order, outlines for a [compact
argument](assets/research-letter.md), [formal theory or
learning](assets/research-theory.md) and [computational and mixed
work](assets/research-computational.md) help; they also serve a requested paper or
teaching document. Preserve useful failures, uncertainty and links to detailed evidence.
Adapt the headings to the question and remove unused prompts; do not turn the note into
a source inventory or test-status report. Memory and writing act on the same document;
do not make a second narrative for the session. For another manuscript, identify the
intended source and read enough surrounding argument to understand what the change
affects. Preserve the requested language, notation, audience and venue. Infer routine
choices from the existing material.

The main note must let its reader explain the question, supported answer, decisive
reasoning and remaining gap, find each live thread's continuation, and choose a next
inference that serves the question.
Explain which branch supplies which part of that argument; a list of links alone
does not do this. A supporting note must let its reader follow and use
one result from stated prerequisites. Put substantial detail there while retaining
the central implication in the main note. For teaching, distinguish understanding
an argument, reproducing a calculation and proving its imported theorems; choose
depth for the actual task. A graduate-level label alone does not establish what
the reader knows. Depth means explaining conceptual steps, not every arithmetic
simplification.

For a detailed concept, source reading, proof, method, experiment or exploratory
route within one question, use [supporting-note writing](references/supporting-notes.md).
An agreed independent research branch has its own folder and `research.md`;
the same guide explains how to connect it to the originating question. For equation
numbers and links across files, use [citation conventions](references/citations.md).
Before creating a shared atom (a concept, theorem, technique, example or result
explanation), use [shared knowledge](../aitp-memory/references/shared-knowledge.md)
to find and compare existing explanations. When a note introduces a central concept that has a
shared entry, link it and reuse or explicitly adapt its conventions rather than
re-deriving it silently. Reuse a current search result; a prose clarification
does not require another search. Writing an answer does not itself require a
durable knowledge page. Load these guides when that task arises, not for every
prose edit.

## Check topic notation before drafting

Before writing or revising a passage that uses notation, compare the topic's
current conventions (its notation note if present, main note and linked
definitions) with the target's definitions and a representative equation.
Reuse current checks and follow only the quantities the passage needs. Where
no convention exists, define the choice at first use and check for collisions.

Match objects by definition, including basis, index order, sign, units and
normalization where relevant. Preserve coherent local conventions and quoted
symbols. Give the translation when importing a result or crossing scopes.
For example, if a source defines $q$ in cycles per length and the topic uses
angular wave number $k$, substitute $k=2\pi q$ throughout the phase. Replacing
$q$ by $k$ in $e^{2\pi i q x}$ would count the factor twice.

A recorded convention can itself be wrong. Trace a conflict to the defining
relation and [check a discriminating case](../aitp-verify/SKILL.md#check-a-derivation).
For a confirmed error within editing scope, correct the definition and affected
uses together. State the old and new meanings, reason and check. Preserve
quotations, historical decisions and raw outputs. If a coherent convention
could be improved, propose the change and its consequences before migrating
shared notation. Keep unresolved alternatives labeled and seek a decision
before relying on a consequential choice. Report any affected uses outside
scope. After drafting, recheck the changed equations, prose, figures and
captions against the same definitions.

## Organize by what establishes the answer

For each figure, name the inference that would be lost if it disappeared.
Keep distinct controls, including null results that rule out an alternative.
Put dense comparisons, units and uncertainties where they can be read together.
Explain in prose what physical mechanism the comparison tests and what
the finite data leave unresolved. For a requested critique alone, return
observations and a revision plan without changing the draft.

Privately identify the question, strongest supported answer, assumptions,
decisive mechanism, evidence and unresolved obstacle. Use this to decide the
order of explanation; do not create another required status document. Give each section an explanatory job:
which question does it answer, and what establishes the answer? Explain what the next
step contributes: resolving an obstruction, supplying an independent check, changing
viewpoint, or establishing a needed result. A justified choice need not be the only
possible route. Use these relationships to remove repetition without cutting out the
decisive inference. A useful branch result enters at its point of use; a folder
inventory or a set of identical section templates cannot supply that argument.

| What carries the claim? | Useful order of exposition |
| --- | --- |
| Formal construction or proof | concrete difficulty; precise objects and hypotheses; mechanism or proof; exceptional cases; physical interpretation |
| A computation or computational method | physical question and approximation; defined observable; method and controls; results with errors; interpretation and convergence limits |
| Theory tested numerically | analytic statement; finite observable that tests it; prediction or possible failure; numerical comparison; scope of the combined conclusion |
| Learning or conceptual explanation | familiar problem; first faithful example; calculation; needed abstraction; return to the original question |

These are dependency orders, not compulsory headings. A method paper may need
its algorithm before an application; a short negative result may need only one
calculation. In mixed work, organize each inference by its evidence, rather
than attaching an unrelated numerics section to a theory essay.

Read [formal theory](references/formal-theory.md) when a construction, theorem
or delicate derivation carries the result. Read
[computational and mixed work](references/computational-and-mixed.md) when
data, algorithms or finite numerical tests carry an inference, including
implementation, computational setup and benchmark tables. A mixed task may
need both; ordinary prose edits need neither in full.

## Write connected paragraphs

Build paragraphs around a developing inference. Start from an object, question or result
the reader can identify, and make clear what each sentence adds: a reason, consequence,
qualification, example or change of viewpoint. Adding a transition word cannot repair a
missing logical connection. Keep the same term and notation for the same object; resolve
vague references when the antecedent could be mistaken. Choose paragraph breaks where
the reasoning or the reader's task changes, without a fixed sentence count or a compulsory
topic sentence for every calculation.

Use continuous prose for a sustained explanation, with equations as part of its sentences.
Lists and tables are useful for actual alternatives, procedures and comparisons. An
internal outline, paragraph-role labels or an editing checklist need not appear in the
delivered article. Keep the prescribed navigation of a research-memory note, and retain
scientifically useful methods, definitions and limitations in the reader-facing text.

Edit a whole passage when its structure is the problem. Remove empty importance claims,
stock oppositions, repeated announcements and conclusions that merely restate the previous
paragraph. Preserve a failed route when it explains a real obstruction. Match the requested
register and the author's inspected samples; natural scientific prose can be formal.
Do not manufacture personality, replace technical terms for variety, or enforce a ban on
particular words, punctuation or useful lists. Already clear prose needs no change.

## Make equations advance the explanation

Before a substantial display, explain what it will resolve. After it, explain
what became visible and why the next step is needed. Define a new object when
its purpose is apparent. An elementary example should expose the difficulty
that survives in the general case, rather than remove it by assumption.

Expand transitions involving a new identity, a sign or normalization, a
projection or inverse, a boundary term, a limit, an approximation, or an
inference from data. Show the representative contraction or calculation that
fixes the convention. Mechanical repetition can follow by a stated symmetry or
move to a linked derivation once the reason is clear. The main text must retain
the decisive implication and the hypothesis that licenses it.

Let paragraphs carry motivation, calculation and consequence. Say what kind of
argument is coming when it matters (preliminary, schematic, an oversimplified route).
Give the premise an inference rests on its own sentence without implying it is the only
one, and locate a failure in one sentence where it occurs. State an outcome plainly and
no more strongly than what was shown. Say separately whether a result is right and
whether the argument given proves it. Avoid repeated
labels such as “Target”, “Checkpoint” and “Claim status” around every equation.
Do not cross a conceptual gap with “obvious” or “after some algebra”. Do not
manufacture an intermediate identity, proof or uncertainty estimate to make an
unfinished argument look complete; identify the precise missing step. In a manuscript,
the [claim table](references/paper-design.md#state-each-claim-at-the-strength-of-its-evidence)
matches phrasing to each status, from a definition to a conjecture.

## Keep the evidence in the right document

For a missing source figure or a completed PDF or figure bundle retained in
a split workspace, follow [the storage agreement](../aitp-cloud-storage/SKILL.md#when-to-use-google-drive).
Ordinary text edits and intermediate builds need no Drive transfer.

In a research-memory note, retain useful relative links to TeX, PDFs, code,
inputs, numerical reports and figures beside the statements they support. Long
derivations and learning material can remain in their primary files. Let the
main note develop its argument through these detailed notes, with specific
assets linked where they support the reasoning. The README explains working
locations; it need not repeat the scientific account. Preserve useful failures
as explanations of why a tempting route does not work.

In a public manuscript, express limitations scientifically and cite the relevant
literature, data or code release. Local queue messages, agent activity and
research-management vocabulary normally belong in the supporting working
records. Keep scientifically relevant numerical tolerances and methods in the
paper; do not remove reproducibility information as mere administration.
Neither artifact is automatically synchronized with the other.

For imported results, use the exact hypotheses and conventions actually read.
Follow [literature guidance](../aitp-research/references/literature.md) when a
needed source is uncertain. Exposition inspired by this Skill is not a reason
to cite Witten. The retained [source analysis](references/witten-corpus-analysis.md)
and [reading census](references/witten-2011-2026-corpus.md) are optional historical
background, not material to load for every writing task. They record where this
Skill's structural guidance came from; they are not an author library and do not make
Witten a default. Authors the researcher chooses to learn from have their libraries in
the researcher's shared collection, as described in
[exemplar authors](../aitp-research/references/exemplar-authors.md).

For requested TeX or PDF delivery, use [manuscript handling](references/manuscripts.md).
Keep the established format. Templates are optional starting points.

## Write Markdown notes for later reading

Markdown is the usual AITP main note. A chat reply can rely on the current
exchange. A saved note should make the question, reasoning and limits clear
on its own, with durable links to the evidence. A requested LaTeX manuscript
follows its venue's typesetting and citation conventions.

Unless the project or researcher specifies otherwise, write each ordinary
prose paragraph on one source line, with one blank line between paragraphs.
Let the reader wrap the text. Use `$...$` inline and `$$...$$` for displays,
with a blank line before and after each display. Preserve metadata, link
conventions and structural line breaks. Apply these defaults to the text
being written or revised. Leave unrelated passages alone.

## Revise the argument as a whole

When a conclusion changes, check its appearance in the opening, assumptions,
dependent derivations, abstract, captions and ending. Repair the affected
passages together. A later disclaimer cannot repair an earlier unconditional
claim. Keep a substantive correction where its scientific consequence belongs.
For changed dependencies or a supporting note removed from the main argument,
use [corrections and retained notes](references/supporting-notes.md#correct-claims-and-keep-earlier-routes-findable).

For a substantial draft, privately make a reverse outline from the text actually written:
what each section and difficult paragraph establishes, what supports it, and what uses it.
Check that these steps support the main answer, prerequisites precede their use, and a
repeated passage adds an explanation or a needed reminder. Repair a missing inference,
misplaced paragraph or unsupported claim before polishing its sentences. Write or revise
the opening and abstract to match the resulting argument. This is an editing operation,
not another maintained document or a required output for a small correction.

After a language edit, compare the changed passage with its source text. Preserve negation,
quantifiers, hypotheses, attribution, conventions, numbers and units, approximation order,
limit order and uncertainty. Keep observation, interpretation and conjecture distinct:
"consistent with" must not silently become "establishes", nor a local construction a
global one. Do not add facts, citations, results or stronger causal claims to make the
prose smoother. A discovered scientific error needs its own check and an explicit
correction within scope; pure wording edits reuse applicable checks.

Read the revised passage as a reader: is the purpose of each object apparent,
is the central step justified, and does the conclusion follow at the stated
generality? For a learning passage, try its target calculation using only the
stated prerequisites and earlier explanations; identify the first unsupported
step instead of supplying it silently from expert knowledge. Such a review can
expose gaps but cannot establish that the learner has understood. Check affected
equations, links and figure definitions. Report
what was edited and what was actually checked. Routine editing requires no
separate research log, and polishing does not certify the underlying science.
