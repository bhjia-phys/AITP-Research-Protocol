---
name: aitp-distill
description: Turn demonstrated research procedures into focused Skills, or revise them from use. Apply when work reveals a transferable non-obvious choice, diagnostic sequence, failure-prevention method or correction to an existing procedure, or when explicitly requested. Concepts and conclusions stay in notes.
---

# Distill a usable research method

Extract a procedure that helps another session perform a task. Work directly
from the actual derivation, code, result, failure analysis or research note.
There is no intermediate knowledge-card format, trial ledger or hash protocol.

If the difficulty comes from AITP's own guidance or how it is triggered,
use [aitp-improve](../aitp-improve/SKILL.md) for that issue. Keep the
research procedure and its checks here.

When distilling from a research topic, work inside
[memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle): recover its
question and the requested scope, reusing current context. Use `research.md` to find the relevant method,
then follow its links to the derivation, code and evidence needed to teach it.
A compressed conclusion alone may omit decisive conditions. A standalone worked
example needs no new research topic merely to support distillation.

## Read when

| When the task involves | Read |
| --- | --- |
| Where a method belongs | [Method placement](../aitp-research/references/method-library.md) and the field's [domain methods](../aitp-research/SKILL.md#domain-methods) |
| A method that comes from a topic | Its main note and linked evidence, recovered through [memory](../aitp-memory/SKILL.md) |
| Revising an existing method | That Skill and the use that contradicted it |

## Decide what is reusable

Look for a non-obvious choice, a useful diagnostic ordering, a method that
avoids a demonstrated failure, or a stable way of obtaining and checking a
result. One worked case can justify a narrow Skill when its decisive choice,
check and limits can be taught from the evidence. This can be a successful method
or an informative failure with a demonstrated way to detect or avoid it; do not
wait for another failure or an explicit request. Repetition alone does not make
a procedure good. Distill at the natural pause after this evidence exists and before a handoff would lose
the reusable choice; preserve the research result and its parent implication first.
Do not interrupt an unfinished decisive calculation to polish a Skill. If use has exposed
an error in an existing Skill, qualify or repair that instruction before using it again.
If the useful operation or its evidence is still unclear,
retain the candidate and missing check in the research note instead of presenting
an untested idea as a demonstrated method.

A physical conclusion, a reference summary or a theorem's exposition normally
belongs in a linked note. A method for applying a theorem under particular
conditions may be a Skill. Do not turn every interesting paragraph into one.
Inspect relevant existing Skills before duplicating a capability; revise the
matching Skill when its scope really is the same. Repairing an existing method's
assumptions, checks or stopping conditions is distillation too.

The default learning loop is use, notice a reusable choice, write or revise one
Skill, and check it on a concrete use. General shareable methods belong under
`aitp-research/methods/<domain>/<method>/SKILL.md` when inclusion in AITP is within
the task's scope. Topic-specific or unreviewed methods can stay in
`topic/skills/<method>/SKILL.md` or the established shared family location. Follow
[method placement and discovery](../aitp-research/references/method-library.md);
there is no central registry to maintain. Record a meaningful validation limit
beside the example: preparing inputs for another system does not establish a
successful calculation. When use contradicts the method, narrow or repair its instructions
and explain the consequential correction in the relevant research note.
Draft or revise in the established local home within the research task's
authorization; routine retention does not require another request to distill.
Publishing or installing the result remains a separate action with its own scope.

## Write directly for the next use

Create a folder and `SKILL.md` in the location authorized by the researcher.
Give its frontmatter a short `name` and a discriminating `description` explaining
when it is useful. In ordinary prose describe the task, required information,
decisive steps and choices, how to check the result, and when the method stops
being applicable. These are content needs, not mandatory headings.

Separate general steps from one machine's account, path, parameter value or
historical workaround. Put substantial background or a worked example in an
ordinary linked reference only when it helps. Preserve a locator to the example
that motivated the method, its decisive validation and an untested boundary. Match the
claimed capability to the evidence: a prepared input is not a demonstrated execution,
a passing implementation control is not physical adequacy, and a procedure supported in
one setting must not silently become a general theorem. Do not require scripts for a procedure that the
agent can perform with existing tools.

## Check with a concrete use

Check name, description, local references and unfinished placeholders with the
host's available Skill validator. When discovery matters, try a request that omits
the Skill name and inspect the evidence actually selected. Include a near miss
where the right response should do less. Then, when practical, apply the instructions
to a small different instance that changes a consequential assumption or input, and
include a plausible case it should reject or qualify. Repeating the motivating example
only demonstrates replay. If no transfer check is feasible, retain that limit and the
narrow demonstrated scope; do not describe the method as generally validated. Inspect whether they select the relevant evidence,
perform the decisive check, and respect the method's limitations. A formatting
pass is not behavioral validation; a hand walkthrough is not an independent test.
The [independent reader](../../agents/aitp-reader.md) in skill-trial mode gives such a test:
it receives the Skill and the new instance, not the motivating example or your
expectations, and reports where the instructions led it astray.
Retain only corrections supported by the observed use.

Ordinary authored examples can stay in the project without another approval
ceremony. Installation into a user's shared skill catalog, publishing, and
changing default behavior use the authorization already supplied for that task;
when absent, prepare the concrete Skill before requesting that additional action.
Do not invent human approval or install a shared Skill merely because drafting
was requested. No fixed number of trials or separate card-approval question is
part of this design. Adding a method to AITP's shared methods changes default behaviour for
every topic, so it is the researcher's decision: propose it at the close of the work that
demonstrated it, with the trial's result and its limits.
