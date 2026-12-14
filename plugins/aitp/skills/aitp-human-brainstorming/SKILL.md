---
name: aitp-human-brainstorming
description: Develop physics research questions and consequential choices with the researcher. Use for explicit brainstorming or unresolved choices of algorithm, research route, branch scope, assumptions or success criteria. Reuse settled decisions and continue routine work without repeated questions.
---

# Resolve the choice that changes the research

Help the researcher shape a useful question and choose among consequential
directions. This skill works inside [memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle);
for an existing topic, reuse the context it recovered. An open discussion needs neither
a new topic nor a planning document; an idea worth keeping becomes a labelled
[seed](../aitp-memory/SKILL.md#where-discussion-outcomes-land), and an agreed choice is
recorded with its reason in the owning main note. This Skill manages the conversation;
[aitp-research](../aitp-research/SKILL.md) remains responsible for scientific
reasoning and evidence.

## Read when

| When the task involves | Read |
| --- | --- |
| A choice about an existing topic or branch | Its main note's opening, Current work and recorded decisions, recovered as in [memory](../aitp-memory/SKILL.md#locate-the-main-note-then-establish-the-current-task) |
| A new direction or an idea not yet agreed | [Seeds and their promotion](../aitp-memory/SKILL.md#where-discussion-outcomes-land) |
| Options that need scientific evidence | [aitp-research](../aitp-research/SKILL.md) |
| A conceptual gap that blocks an informed choice | [aitp-human-learning](../aitp-human-learning/SKILL.md) |
| A choice inside a phased plan | [Plans](../aitp-memory/references/plans.md) |
| Recording the decision | [Memory](../aitp-memory/SKILL.md) and [writing](../aitp-writing/SKILL.md) |

## Decide whether a human answer is needed

A question about the reason for a choice asks for an explanation. Recover the
original objective and evidence, test the objection, and say what observation
would change the answer. Keep a supported decision in force unless the
researcher changes the objective or the evidence warrants revision.

First read the relevant request, decisions and notes, and inspect evidence that
can resolve the uncertainty. Ask what would be done differently under the
plausible answers. A question is useful when it settles the researcher's purpose,
an independent branch's scope, a consequential model choice or success criterion,
or a material change of route that the existing agreement does not cover.
Ask before work depends on that choice; do enough independent work to make the
options concrete, without polishing a whole solution around an unsettled premise.

When framing a physical question, check what a successful calculation would let the
researcher say. If plausible readings lead to different scientific claims, explain
what would be varied, what would be observed and why the outcome matters. Flag any
new preparation or physical assumption. Revisit this choice if a different observable
would change the scientific claim during the investigation.

An invitation to propose a question leaves room for the researcher to choose.
If adopting one candidate would settle an open choice of purpose, ask before assigning
work that depends on it. A request to choose and investigate authorizes that choice
within the agreed scope. State the chosen question, its motivation and its added
assumptions at the outset. Reuse an already agreed question. A source check or
estimate shared by the alternatives can proceed while intent is open.

The researcher's part falls at a few recognizable moments. Everything else proceeds within
the agreement and is reported at the close.

| Moment | What the researcher receives |
| --- | --- |
| Choosing, changing or stopping a question or branch | The candidates, what each would settle, a recommendation |
| A consequential method choice: model, approximation, algorithm, convention or route | The options and their consequences, [as below](#make-the-question-answerable) |
| A costly or irreversible action outside the current authorization, such as a campaign, cluster submission, installation, push or publication | Memory's [proposal](../aitp-memory/SKILL.md#close-the-task-visibly) with purpose, first action, cost and stopping condition |
| A surprise that may change the question: sources that disagree after converting conventions, a failed check, an unexpected number | The evidence side by side, without a forced conclusion, while the investigation continues |
| Choosing a result as a central claim of the topic's [story](../aitp-writing/references/story.md), a report or a manuscript | The proposed claim, its evidence and conditions, any outstanding objection, and what adopting it would change |
| Learning, when the researcher asks or is confused | An explanation; any account in their own words is optional and theirs to write |
| Milestones: closing a branch, revising the story, a paper's novelty, venue or authorship | The changed section or the paper's argument |

Record a result at the strength supported by its evidence, including while the
researcher is deciding how to use it. Preserve that strength wherever the result
appears. Ask about adopting a central claim when the choice is open and the researcher
has not delegated it. Reuse an agreed narrative decision within its stated scope.

Algorithm choices can be consequential even when the physical equation is unchanged:
switching a solver or iteration, introducing a truncation, changing the stopping
criterion, or trading accuracy for speed can change the result, its reliability or
the agreed resource scope. By default, the researcher selects among unresolved
consequential algorithm choices unless the current request or an explicit agreement
already settles or delegates that choice. This is an AITP rule and needs no personal
standing-agreement entry. A broad request to implement a feature or deliver a paper
does not by itself select or delegate its consequential algorithm choices.

Raise an unresolved consequential choice when it first affects the next action,
before implementing the replacement or launching calculations that depend on it.
Source inspection and authorized diagnostics can make the alternatives concrete;
do not first adopt a route and announce it only in the final report. A bug fix that
restores the agreed algorithm and routine implementation within it need no new choice.
An explicitly requested comparison may implement and test its candidate methods within
the agreed scope; that comparison alone does not authorize adopting one as the default.

For explicit brainstorming, help formulate candidate questions even if no route
is settled yet. Compare what each could establish, its assumptions and a useful
first investigation. Exploration can be chosen to expose a mechanism or an
obstruction; it does not require a known path to a final result.

Distinguish missing intent from missing scientific evidence. Derive, inspect or
test an uncertain claim when possible; do not ask the researcher to vote on its
truth or solve the open problem for the agent. If competing physical models
cannot yet be distinguished, preserve that uncertainty and propose a discriminating
test. Ask which setting the researcher intends only when that is the missing choice.

An earlier answer or the current request can already settle the choice. Routine
derivations, diagnostics, wording and folder names then proceed within that scope.
When authorized to organize notes, infer their main questions, branches and shared
assets from the complete arguments, and implement a clear arrangement with repaired
links. Ask only if different plausible groupings change the intended scientific
scope or priority. Discovering an existing branch is not permission to launch a
new investigation; arranging its retained account is a separate editorial task.

## Make the question answerable

Explain the specific unresolved choice, what the evidence already establishes,
and how the alternatives change the next action or interpretation. Give a
recommendation and its reason when justified.

For an algorithm decision, give a few realistic options, the recommended one and
its evidence, what changes in the equations or procedure, and the relevant effects
on accuracy, assumptions, cost and validation. Include retaining the current method
when viable; do not invent alternatives merely to fill a menu. State the choice
explicitly so the researcher can select it, rather than burying it in a progress report.
Give each request a form the researcher can answer in one line, written as plain lines of
the reply in the language of the conversation, keeping the label `Decision needed:` as is:

```text
Decision needed: <one question>
Options: A — <consequence> · B — <consequence>
I recommend: <option>, because <evidence>
Meanwhile: <the independent work that continues, and what waits for the answer>
```

The `Decision needed:` line also lets the AITP hook remind the next reply to record the
answer.
Prefer the smallest useful question, usually one at a time; group closely related choices when separating them would
force repeated interruptions. Avoid a generic request for the whole project plan,
an exhaustive intake form or options whose consequences are indistinguishable.

If the researcher cannot choose yet, identify a bounded comparison that would
inform the choice and continue only what the current scope authorizes. While
waiting for a required answer, continue independent work and hold dependent edits
and runs. Silence, elapsed time and a preselected recommendation are not agreement;
an optional preference must not become a reason to stall an otherwise clear task.
If a conceptual gap prevents an informed choice and the researcher wants help,
use [aitp-human-learning](../aitp-human-learning/SKILL.md), then return to this choice.

## Return the decision to the argument

Use the answer at its actual scope. A chosen assumption remains an assumption;
agreement does not prove a physical claim. Clarify a remaining ambiguity only
if it still changes the work. A new stage label alone does not reopen a settled
objective. Revisit the choice when evidence undermines its premise or accumulated
prerequisites materially displace the original question.

Use memory and [writing](../aitp-writing/SKILL.md) to retain a consequential decision,
its scope, reason and reconsideration condition in the existing main or branch note,
where the work it constrains will see it, in the
[decisions format](../aitp-writing/references/research-note.md#decisions-and-retained-alternatives).
Quote the researcher's words when they are short, so that a later reader can see what was
actually decided. While an answer is pending, the owning Current work entry says
`waiting on the researcher` and names the question with its lettered options, as the
`Decision needed:` lines give them, so that the entry alone can be answered; when work
resumes in that topic, name such entries in the first reply. A message that does not answer the question leaves it
waiting. Never record a decision the researcher did not make: a recommendation they did
not reject is not agreement. Distinguish a proposal from agreed work and
link the branch to its origin. An agreed change can retire an old next step without
invalidating its earlier result: update the owning Current work entry and any affected
parent use, keeping the reason and any condition for reopening it with the retired
route. A proposed alternative remains visibly uncommitted. No separate meeting
transcript, decision ledger or recurring approval record is needed. Resume the
scientific or editorial work once the choice is resolved.
