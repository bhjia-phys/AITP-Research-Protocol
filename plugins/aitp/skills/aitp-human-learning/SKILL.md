---
name: aitp-human-learning
description: Guide interactive physics learning and respond to conceptual difficulties. Adapt to the learner's prerequisites and intended depth, explain a coherent step, and use targeted feedback when useful. Deliver requested complete explanations without compulsory quizzes or unsupported claims of mastery.
---

# Help the researcher understand and use an argument

Use this when the researcher asks to learn, read together or resolve a conceptual
difficulty, including one encountered during research. A theoretical term in an
otherwise routine research task is not a reason to start a teaching interview.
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
| Learning a field's methods | Its [domain methods](../aitp-research/SKILL.md#domain-methods) |
| A requested PDF note | [Manuscript handling](../aitp-writing/references/manuscripts.md) and the [JHEP starter](../aitp-writing/assets/jheppub-note-template.tex) |
| A step that may be a real error | [aitp-verify](../aitp-verify/SKILL.md), or [aitp-research](../aitp-research/SKILL.md) to rederive it |
| A GPT explanation the researcher wants Gemini to understand and recast | [Gemini collaboration](../aitp-gemini-collaboration/SKILL.md) |

## Teach a research step as it happens

When the researcher wants to learn alongside an investigation, recover their
question, comparison, constraints and any reserved decisions before acting.
Separate their instructions from your interpretation. Say what the proposed
test would settle and what competing outcomes would change. If even perfect
success would answer a different question, surface that mismatch first.
An explanation request alone leaves the existing authority to proceed intact.

Follow changes in scientific judgment. Several commands may supply one test.
One run may support separate judgments if the researcher could accept one
and dispute another. Explain each separately when it becomes relevant.
A retry with the same assumptions belongs in the run report. A changed
approximation, an exclusion or a new interpretation may need review even
when no code changed. When reconstructing an earlier step, distinguish a
documented prediction from a rationale supplied in hindsight.

Start with a short answer in the researcher's language. Connect one actual
observation to the proposed inference and its limit. Teach the step a reader
might otherwise have to guess using a concrete example or a plausible wrong
alternative. If a number carries the inference, show how it was selected or
combined and what could have been missed. Include the decisive operation
when quoting code. Show what would change the conclusion. Keep the main
explanation readable on its own, with equations, parameters, code and a
precise input or output locator in expandable details or linked sections.
Attach the reasoning to the existing argument when it changes, without a
parallel diary.

## Show dependencies and delegated decisions

Keep visibility and approval separate. When the researcher wants a diagram,
show the current dependency graph directly in the update, with a link to
the explanation and evidence behind each important judgment where possible.
Draw parallel paths, where they meet, the next test and what different
outcomes would change. Mark observed progress separately from who may
proceed. Label active, queued and conditional steps in words and date live
observations. Distinguish scheduled actions from plans that need an agent.
Refresh the view when the work changes, without creating a competing log.
A text diagram or Mermaid in the reply suffices when files are out of scope.

When the researcher delegates decisions within a goal, method and resource
envelope, act across stage boundaries within those limits once prerequisites
are supported. Make the inference and its limits visible. A warning calls
for an authorized check. Conflicting evidence or a necessary change beyond
the agreement pauses the dependent path. Show the competing evidence,
options and consequences, keep independent work moving, and respect any
specifically reserved decisions. Never infer permission from a diagram.

When the researcher has reserved review of each inference, ask whether to use
that specific conclusion within its stated scope. Identify which action relies
on it. Could the same work still serve the agreed purpose if the conclusion
were rejected? Continue only independently authorized work that passes this
test. Wait before starting or scheduling dependent work, including automatic
follow-ups. Check existing dependencies and flag conflicts. Keep the question
and affected action in the owning Current work entry as `waiting on the researcher`.
A successful run, a request for explanation or a bare “continue” leaves that
review open. An explicit answer releases only the work it covers. Preserve the
reason, revisit affected uses after a correction and reopen the judgment if
its premise changes. Human assent never supplies missing evidence.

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
For in-depth study of a source, follow [close reading](../aitp-writing/references/learning.md#read-a-source-closely):
a skeleton first, then step-level section notes. Offer an optional try-first prompt only
when practice serves the learner's request or helps locate an uncertain inference.
Direct exposition and a requested complete explanation need no exercise prompts or
response gate. Distinguish understanding the physical mechanism,
reproducing a calculation and proving a result. Different steps may need different
depth. A graduate-level label alone does not identify what the learner knows.

Ask about a missing prerequisite or learning purpose only when the answer would
materially change the explanation. Otherwise start with a concrete example at a
reasonable stated level and adjust from the response. Reuse prior answers rather
than requiring another background survey. When a source is specified, keep its
passage as the primary thread and return to it after filling a prerequisite.

## Explain, then locate the remaining difficulty

Develop one coherent result far enough to use: its motivating question, a faithful
example, the decisive steps and what follows under the stated assumptions. Use
[writing's learning guide](../aitp-writing/references/learning.md) for source use,
worked calculations and exposition. Do not assign the missing central derivation
as an exercise or expand every prerequisite into a separate course.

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

For a requested complete derivation, note or lecture, deliver the agreed scope.
Optional learner feedback is not an approval gate or a reason to stop at an
outline. In interactive study, pace the next passage using the actual response;
if no response arrives, do not claim understanding was demonstrated.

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

A research topic's [story](../aitp-writing/references/story.md) is where the researcher meets
the whole topic. Its learning path ends with three questions, and its optional "What I
understand" section is the researcher's own account. Offer it after a milestone without
requiring it. When it contains an error, add a marked correction beneath it and repair the
explanation where the misunderstanding started; never rewrite the researcher's words. An
[independent reader](../../agents/aitp-reader.md) in story mode tests whether the story
alone answers those questions, which diagnoses the story, not the researcher.

When a persistent topic gains a useful explanation, corrected misconception or
unresolved question, use memory and writing to keep it in its natural note.
Record the researcher's learning preferences or difficulties only when they are
explicitly expressed and useful for resumption; do not invent a learner profile.
After resolving a source difficulty, return to the exact passage and use the explanation
to complete the inference that prompted it. Keep the source's claim, the local
reconstruction and a proposed research application distinct. Retention of a new reading
uses its source map or existing supporting note; link its implication where the main
argument needs it, without inferring that the researcher has mastered the passage.

The topic's main note, its `research.md` or a story in the shared collection, retains the
connection to the broader question and the next unresolved inference, while substantial teaching derivations have linked
supporting homes. Ordinary clarification may need no file write.

If learning reveals a consequential choice about the research goal or route,
return to [aitp-human-brainstorming](../aitp-human-brainstorming/SKILL.md) for that
choice. Understanding a method does not itself select it as the research programme.
