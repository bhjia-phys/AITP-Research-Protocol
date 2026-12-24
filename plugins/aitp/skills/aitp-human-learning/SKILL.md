---
name: aitp-human-learning
description: Guide interactive physics study, explain a difficult step or examine a supplied AI argument. Adapt depth and pacing without assuming mastery or requiring a quiz.
---

# Help the researcher understand and use an argument

Use this when the researcher asks to learn, read together or resolve a conceptual
difficulty, including one encountered during research. Concise factual answers,
status recalls, and routine research or code execution—even when they mention a
theoretical term—do not trigger step-by-step teaching or unrequested teaching
diagrams.
This skill works inside [memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle);
reuse the topic context it recovered when present. A standalone explanation needs no new
research folder; what it produces lands as memory's
[discussion outcomes](../aitp-memory/SKILL.md#where-discussion-outcomes-land) describe.

## Read when

| When the task involves | Read |
| --- | --- |
| Explaining, deriving or teaching in writing | [Learning from sources](../aitp-writing/references/learning.md) |
| Studying a paper or lecture in depth | [Close reading](../aitp-writing/references/learning.md#read-a-source-closely), starting from its reading in the [shared collection](../aitp-memory/references/shared-knowledge.md#keep-source-readings-usable) |
| Following a highlight into a derivation or exploring linked reading notes | [Zotero and Obsidian example](../aitp-memory/references/zotero-obsidian.md) when either tool is in use |
| Several papers that must be combined into one understanding | Research's [synthesis across sources](../aitp-research/references/literature.md#synthesize-several-sources) |
| A concept the researcher's collection may cover | The shared knowledge index, once, and the entries it names |
| Preparing a NotebookLM or Gemini Notebook session with selected sources | [NotebookLM study](../aitp-notebooklm/SKILL.md) |
| A requested faithful translation or bilingual study edition of a paper, lecture, supplement or reading slice | [Literature translation](../aitp-translate/SKILL.md) |
| Evaluating claims from a supplied AI conversation | [External AI conversations](references/external-ai.md) |
| Learning a field's methods | Its [domain methods](../aitp-research/SKILL.md#domain-methods) |
| A requested PDF note or authorized living lecture PDF | [Manuscript handling](../aitp-writing/references/manuscripts.md) and the [JHEP starter](../aitp-writing/assets/jheppub-note-template.tex) |
| A step that may be a real error | [aitp-verify](../aitp-verify/SKILL.md), or [aitp-research](../aitp-research/SKILL.md) to rederive it |
| A GPT explanation the researcher wants Gemini to understand and recast | [Gemini collaboration](../aitp-gemini-collaboration/SKILL.md) |

For learning alongside an investigation, code-paired numerical study, dependency
diagrams or reserved reviews, consult
[learning during research](references/learning-during-research.md).
Honor reserved reviews before taking dependent actions. A request for
explanation alone leaves the existing authority to proceed intact.

For review, use the reader's actual questions and the passages they covered.
An audio recap can explain a physical example, a map can show dependencies,
and a practice question can test a changed assumption. Choose the requested
form locally by default. Use the notebook guidance above for a requested or
agreed notebook workflow. Resume ordinary close reading directly at the last
unresolved step, even if a generated overview has covered later sections.

## Establish the useful depth

Recover the actual question, known prerequisites and requested outcome from the
conversation and relevant notes. When the researcher keeps a shared knowledge
collection, read its index once and use the entries for the concepts and sources
being studied. When studying a paper or lecture, start from its reading there if
one exists. Follow the [reading agreement](../aitp-research/references/literature.md#apply-the-reading-agreement)
before detailed discussion. Check the selected sources, verify agreed
filing and then update the linked notes. Reuse completed work. Flag gaps
and continue from available evidence. Start with the relevant passage and
its bearing on the question. In an authorized reading update preserve the
researcher's questions and separate any added reconstruction, with checked
locators and with the researcher's own corrections marked as theirs; see
[shared knowledge](../aitp-memory/references/shared-knowledge.md#keep-source-readings-usable).
Keep ordinary study directly in the primary source unless translation is
requested or covered by the workspace agreement. When using
[aitp-translate](../aitp-translate/SKILL.md) for a passage, scheduled reading
slice or full lecture-note PDF/Markdown, align terminology with the existing
reading map, record any printed-vs.-PDF page offset alongside source locators,
and return to the checked passage without treating a translation as
demonstrated understanding.
For in-depth study of a source, follow [close reading](../aitp-writing/references/learning.md#read-a-source-closely):
a skeleton first, then step-level section notes. Offer an optional try-first prompt only
when practice serves the learner's request or helps locate an uncertain inference.
Direct exposition and a requested complete explanation need no exercise prompts or
response gate. Distinguish understanding the physical mechanism,
reproducing a calculation and proving a result. Different steps may need different
depth. A graduate-level label alone does not identify what the learner knows.

Ask about a missing prerequisite or learning purpose only when the answer would
materially change the explanation. Otherwise, for an unfamiliar topic or subfield
in interactive study, default to a graduate-beginner starting level: begin with a
concrete example, state basis choices and symbol meanings explicitly, and ground
"standard" starting formulas instead of assuming textbook familiarity. When the
learner has fluency in an adjacent subfield, anchor unfamiliar constructs to known
counterparts (such as basis cutoff versus plane-wave cutoff, bare exchange versus
screened self-energy, or Bloch-band versus Wannier/cRPA projection) while naming
where the analogy breaks; when conceptual grounding helps, tie abstract control
parameters (such as filling or field) to concrete experimental knobs (such as
gate voltages). Reuse prior answers rather than requiring another background survey.
When a source is specified, keep its passage as the primary thread and return to
it after filling a prerequisite.

## Explain, then locate the remaining difficulty

Develop one coherent result far enough to use: its motivating question, a faithful
example, the decisive steps and what follows under the stated assumptions. Use
[writing's learning guide](../aitp-writing/references/learning.md) for source use,
worked calculations and exposition. Do not assign the missing central derivation
as an exercise or expand every prerequisite into a separate course.

In interactive study, present one logical step at a time rather than dumping a
multi-stage derivation in a single block, and keep intermediate algebraic
transitions explicit instead of skipping steps deemed elementary. Write out complete
explicit equations for every substantive step—rather than paraphrasing matrix blocks,
mean-field or interaction terms, renormalization factors or projection matrix elements
in prose—stating symbols, indices, normalizations, units and active assumptions; when
a full multi-index expression is dense, pair it with a one-line stripped-down core
case so the mechanism stays transparent.

Whenever geometry, structure, numerics or workflow carries the intuition during
interactive study, proactively show a clean visual figure alongside the equations
without waiting to be asked. When local models, scripts, outputs or paper PDFs are
available, prefer plots from actual small numerical checks (such as cutoff
convergence, orbital weights, real-space densities, curvature maps, spectra or
matrix-element checks) or the paper's actual figure (rendered inline when supported,
or cropped at high resolution from the local PDF if the host cannot render PDFs
inline) over schematic cartoons alone; pair them with schematic geometry or workflow
maps where useful. Label visual elements to match the derivation's symbols and inspect
each rendered plot before showing it for font or glyph rendering, label collisions,
legend-to-data consistency, and sign or boundary artifacts. When multi-stage study
uses a side-pane visual Markdown artifact on a host that supports one (paired with the
interactive formula-and-dialogue pane), keep a single cumulative visual board and
prepend each new figure with a brief reading note at the top via a targeted
edit—never by overwriting the file—so the latest visual sits immediately in view while
earlier figures stay scrollable below (unless the learner asks for chronological
order).

If “I still don't understand” follows a correct derivation, find the first
transition the learner cannot reproduce. Change representation. For example,
follow two explicit amplitudes through the measurement, then return to the
missing line in the original notation. Repeating the abstract conclusion
or starting an outside consultation does not locate that transition.

At a meaningful conceptual boundary, invite a specific question or, when it would
help the next passage, a small prediction, calculation or explanation in the
learner's own words. Target the uncertain inference rather than asking only
"Do you understand?" A changed assumption can reveal more than repeating the
definition. Do not interrupt every equation or impose a quiz before continuing.
Respect a preference for direct exposition.

When the response reveals a difficulty, locate the first missing definition,
operation, assumption or physical interpretation. Change the explanation or
example there before building further on it. Treat an objection as a possible
scientific error too: use [research](../aitp-research/SKILL.md) to check the disputed
step, rather than assuming the learner is confused. Agreement is not verification.
If a manual sign, factor or index check catches a slip in a prior reply, state the
error and correct the affected expressions openly rather than silently shifting
notation.

For a requested complete derivation, note or lecture, deliver the agreed scope.
Optional learner feedback is not an approval gate or a reason to stop at an
outline. In interactive study, adapt pacing dynamically from the actual response:
slow down to smaller single-concept chunks with explicit visual and algebraic
micro-steps whenever a foundational formula is questioned, and speed up—compressing
settled transitions—when the learner confirms understanding or asks to move on. If
no response arrives, do not claim understanding was demonstrated. When the
researcher is writing their own progressive lecture guide or personal study notes
after discussion, pause at each logical block once the concept, source passage
and any paired numerical check are clear so the researcher can organize and write
the passage themselves (directly in `.tex`/Markdown, or drafted in their own
words for faithful TeX transcription without stylistic rewriting; an optional
3–4 line checkpoint of symbols or logical joints to bridge is fine when helpful).
When reviewing a researcher-authored passage, check equations, conventions,
assumptions and claim strength with [aitp-verify](../aitp-verify/SKILL.md) and
handle requested TeX, BibTeX or figure plumbing without rewriting their voice or
silently patching over a derivation slip—locate the exact failing transition so
the researcher resolves it themselves.

## Retain only what helps continuation

Distinguish an explanation supplied, understanding reported by the researcher,
and a particular step demonstrated in their response. Evidence for one step does
not establish mastery of a whole topic. Use these observations to adapt locally;
do not create learner scores, a mastery registry or a transcript by default.

When evaluating a substantial learning collection, a fresh session can test whether its
navigation and explanations support a new question or changed assumption. Give that
session only the intended reader resources and keep the evaluator's expectations
separate. Record the first unsupported inference, wrong transfer, or unreachable
prerequisite and repair the explanation at that point. Distinguish a documentation-use
test from an unaided attempt: if an answer key is visible, successful repetition is not
independent reconstruction. Such trials diagnose an artifact; they do not demonstrate a
human learner's mastery, speed or retention, and are not a default assessment workflow
for ordinary conversation.

Keep the researcher's own account of what they understand in their words.
If a correction is needed, mark it separately and repair the explanation at the
point where the misunderstanding arose. Once a researcher-authored derivation in
their personal lecture guide is verified, link it from the relevant reading or
topic note as demonstrated understanding of that step rather than maintaining a
duplicate AI explanation.

When a persistent topic gains a useful explanation, corrected misconception or
unresolved question, use memory and writing to keep it in its natural note. When the
researcher maintains a personal lecture PDF (`lectures/.../main.tex` with `ai-reference/`),
archive resolved Q&A derivations directly under `ai-reference/` (or the relevant source
section note) rather than creating one-question Markdown cards per turn; reserve
standalone `questions/*.md` cards for genuinely unresolved multi-session puzzles.
Record the researcher's learning preferences or difficulties only when they are
explicitly expressed and useful for resumption; do not invent a learner profile.
After resolving a source difficulty, return to the exact passage and use the explanation
to complete the inference that prompted it. Keep the source's claim, the local
reconstruction and a proposed research application distinct. Retention of a new reading
uses its source map or existing supporting note; link its implication where the main
argument needs it, without inferring that the researcher has mastered the passage.

The main note connects the broader question to the next unresolved inference.
Link substantial teaching derivations from there. Ordinary clarification may
need no file write.

If learning reveals a consequential choice about the research goal or route,
return to [aitp-human-brainstorming](../aitp-human-brainstorming/SKILL.md) for that
choice. Understanding a method does not itself select it as the research programme.
