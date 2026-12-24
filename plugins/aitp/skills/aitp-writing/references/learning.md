# Learn from a source and develop the explanation

Use this for conceptual learning, a lecture companion, or a teaching derivation.
Use the existing main-note context when this belongs to a persistent topic.
An ordinary explanation needs no new files. Teaching prose, research synthesis
and publication prose have different jobs even when they share a PDF format.

## Set a useful learning target

Use the reader's stated prerequisites, question and intended outcome. For
interactive calibration and conceptual feedback, use
[aitp-human-learning](../../aitp-human-learning/SKILL.md); do not add a separate
intake or assessment here. A field-standard method may still be new to a graduate
student. This guide concerns the explanation's content and structure.

Choose the needed depth for the passage; different parts can have different jobs:

| Intended use | What the explanation must supply |
| --- | --- |
| Understand | Meaning, conditions, mechanism and the role of each imported result. |
| Reproduce | Stated inputs and justified steps sufficient to repeat the calculation; explicitly stated technical theorems may remain external. |
| Prove | Proofs of indispensable results beyond the agreed prerequisites, to the strength used. |

For a requested detailed derivation, normally make the central calculation
reproducible. Do not infer a demand to prove every background theorem from
"self-contained". For an imported theorem, explain its objects, hypotheses,
conclusion, relevant normalization and exact use; a citation alone does not do
this. A missing proof remains an external dependency, not a proof supplied here.
Keep formal manipulations and physical assumptions identifiable at their use.

## Keep a primary reading thread

When learning an existing lecture or paper, retain its argument as the current
thread and identify the relevant version, section and equation. If the shared
collection has a reading of the source, start from it, and improve it when the session
establishes something new; see
[source readings](../../aitp-memory/references/shared-knowledge.md#keep-source-readings-usable). Explain the
problem that motivates the passage before expanding its steps. Preserve the
source and write complementary explanations at useful logical boundaries;
wholesale rewriting or a multi-source survey is not the default. When the
researcher explicitly requests a translation, a faithful 1:1 edition from
[aitp-translate](../../aitp-translate/SKILL.md) preserves the author's
paragraphs, formulas and qualifiers and flags suspected source slips only with
explicit translator notes—keeping it distinct from both step-filling source
readings and the researcher's own living lecture guide.

Bring in another source to resolve a specific missing prerequisite, supply a
different example, check a disputed step or extend beyond the primary source's
scope. Translate conventions before combining formulas. Distinguish what the
source states, what the note reconstructs and what remains unresolved. Return
to the original passage after the gap is addressed. Broad synthesis is useful
when it is the requested task or the relevant connections have been developed.

The topic's main note can initially give a short account of the overall question,
the connections established so far and the remaining obstacles. Put sustained
reading and calculations in supporting notes and integrate their implications
when they change that account. A concise main note does not constrain the length
of a teaching derivation. When the researcher maintains an ongoing,
chapter-by-chapter personal lecture guide (TeX/PDF) paired with small numerical
verification checks, keep `research.md` and shared readings as the primary
working memory and **default to researcher authorship** whenever they describe
the guide as their own notes: prepare only the compilable TeX/BibTeX scaffold,
roadmap or section stubs, and joint numerical figures
([manuscript handling](manuscripts.md)); let the researcher organize and write
each passage after discussion (directly in `.tex` or faithfully typeset from
their Markdown draft without rewriting into AI prose); and audit equations, sync
`\cite{...}` and compile on request while surfacing any conceptual or algebraic
slips for the researcher to repair rather than masking them silently. Draft full
agent-authored chapters only when explicitly requested, keeping any AI reference
drafts separate from researcher-authored chapters. Do not duplicate the living
note or recompile on routine turns.

## Read a source closely

To study a source in depth, read it in two passes.

**First, a skeleton reading.** Read the introduction's opening and ending, all section
titles, and the first and last sentences of each section. Write the source's chain of
questions and the job of each section. This map sets the reading order, which can follow
dependencies rather than the source's own order. For example, a finite-dimensional
section can be read before the general section it motivates.

When the first section note of a source is written and the source has no map yet, create
one. A stub is enough: the version, the section list, and a link to the note. Complete the
skeleton as the reading extends.

**Then read section by section.** The unit is a step of the argument, whether a displayed
equation or a sentence; gaps often sit in prose such as "in exactly the same way". Read
every sentence, footnote and equation, and record that coverage. Write out only what the
reader cannot supply:

- **Hard steps.** Supply the complete missing inference. When practice serves the
  learner's request, offer a short optional try-first prompt before its explanation;
  direct exposition and a requested complete note need no exercise gate. Distinguish
  what is quoted from the source, what is imported (with the theorem and its locator),
  and what is reconstructed here (with how it was checked)—filled steps are where a
  written explanation most often errs.

  Make that attribution in **natural prose** by default (for example, "Section 4.1
  states Eq. (12) without expanding the norm derivative; differentiating
  $N^{-1}\tilde u$ directly gives ..." or "By Theorem 3.2 of [Ref], ..."), rather than
  stamping bold metadata tags (`**Quoted:**`, `**Imported — source scope:**`,
  `**Reconstructed:**`, `**Source & verification.**`) at the start of every paragraph
  or bullet. Reserve explicit line-by-line tags for contested steps or raw audit
  checklists. A displayed calculation inherits the attribution of its introducing
  paragraph; split a block only where its support changes. Give a substantial missing
  inference a stable heading for direct links; keep routine substitutions in the
  explanation. A question page should reach the needed atom, exact source step and
  return to the question without requiring the reader to navigate an entire
  bibliography.
- **Two layers.** Gaps that block following the argument come first. State domains,
  boundary assumptions and control of limits where the current inference needs them.
  Proof details beyond the agreed depth can sit in an optional layer, with the imported
  result and its assumptions explicit in the main argument.
- **Details worth remembering.** Record each briefly, with what it does and where it leads:
  a footnote that reveals a choice, a general statement made for later use, an analogy, a
  surprise, or an alternative route. Such a detail often explains a hard step.
- **Compressions and claimed errors.** Mark the steps the source compresses. Distinguish a
  wrong source formula from an error in the note, and distinguish both from a premise that
  the source assumes without proving. Keep a source-error claim separate until an
  independent derivation, limiting case or counterexample checks it; record the edition
  and exact passage beside that step. Explain which downstream uses change and which
  remain conditional. A counterexample to a general lemma does not automatically refute
  the special physical family that motivated it. Keep unresolved research consequences
  provisional under the shared-knowledge rules.

**Let the reader steer.** The reader reads the section and marks where they got stuck, and
those steps come first. For a load-bearing derivation, the reader's own rederivation is
the best note; the written filled step is its answer key.

The main note can [connect the learner's questions](../../aitp-memory/references/shared-knowledge.md#connect-learning-questions)
and link each answer to its source reading.

## Develop one result far enough to use it

Choose a meaningful result, not a fixed page count or one isolated display.
Introduce its physical question, work a small example that retains the actual
difficulty, and introduce abstraction when it becomes useful. Continue through
the decisive calculation, a relevant check and the interpretation. These are
expository needs, not mandatory headings or nine repeated boxes.

A teaching note earns its length by making an operation learnable. Let the reader see
why a tempting shortcut fails, how a new object repairs the difficulty, and how the
worked example returns to the question. Keep a useful failed route even when a specialist
paper could state the successful construction directly. Explain the step that is new
to this reader; compress a genuinely repeated operation only after showing it once.
Use writing's [paragraph guidance](../SKILL.md#write-connected-paragraphs) to connect
these steps without turning every paragraph into a labelled teaching exercise.

For each substantive step ask: can the reader perform it from a previously
explained operation and the allowed prerequisites? Expand a new idea, theorem,
boundary condition or convention-sensitive transformation where needed. Several
mechanical operations may share a display. A name or dictionary definition of
an object is not necessarily enough to use it in a calculation. Write out the
concrete expression itself rather than summarizing a matrix block, coupling or
projection in prose, with its indices, normalization, units and active assumptions
explicit, and follow a dense multi-index display with a simpler core case when that
exposes the mechanism.

An example of an obstruction must exhibit the obstruction. A zero or trivial
case may check notation but cannot replace a case with nonzero curvature,
noncommuting operators or the boundary term being studied. Give a representative
worked calculation before assigning a related exercise; an exercise must not
carry the missing central argument. Link longer prerequisites with an explicit
reading order when necessary, and keep enough local explanation to follow the
present step. Apply [supporting-note guidance](supporting-notes.md) to the whole
explanation, including its captions and exercises.

Tie a check to the formula and inference actually written. Reusing the same mistaken
expression on both sides does not test it. Where useful, compare with an independent
identity or a case that distinguishes the proposed answer from a plausible wrong one:
noncommuting densities, a nonzero boundary term, a complex phase, or a normalization
fixed by a second method. State the reach of a finite calculation. It may refute a
universal assertion, but a successful finite test does not prove an infinite-dimensional
closure, domain, limit or gravitational-identification theorem.

## Use feedback and review to improve the next passage

Use [aitp-human-learning](../../aitp-human-learning/SKILL.md) for dialogue and
interpretation of learner feedback. Deliver the agreed artifact and distinguish
an authored explanation from understanding demonstrated by the learner.

Read the passage in order using the declared prerequisites. Try to reconstruct
its target calculation and identify the earliest missing definition, premise,
operation or physical interpretation. Check that a change of assumptions does
what the prose claims. Correct a local gap and its affected uses; do not expand
every linked prerequisite into a textbook. Distinguish a derivation error from
a valid argument that still needs better teaching. Source checks, a reviewer
exercise and the learner's feedback provide different evidence. Report their
actual scope without a mandatory audit manifest or a claim of proven pedagogy.

For a substantial teaching artifact, choose a small number of questions it promises to
make answerable: perform the decisive operation, explain the role of a hypothesis, or
locate the step affected by changing it. When a fresh reader is available and warranted,
give that reader only the artifact, its declared prerequisites and these questions;
withhold the writer's conversation, intended answers and review hints. Ask where the
text first becomes insufficient, and repair that passage and its uses. Source-assisted
scientific checking is a separate task. A model may fill a gap from prior knowledge, so
require it to locate the step in the text; a correct answer alone does not show the
explanation is sufficient. This tests the artifact, not a human learner's mastery, and
adds no exercise gate to a request for a complete explanation.
