---
name: aitp-verify
description: Check whether evidence supports a scientific claim or physical identification, verify results, numbers, references and documents, or assess another model's review. Use before a new, changed or disputed consequential claim enters a decision, a main note's opening or a manuscript, or when asked to check, review or audit. Reuse applicable checks for unchanged claims; routine wording edits do not require scientific revalidation.
---

# Check work before it is relied on

A claim is relied on once it enters a decision, a main note's opening, a hand-off or a
manuscript. Before relying on a new, changed or disputed consequential claim, check the
evidence relevant to that use. Ask which plausible error could survive the way the
result was produced, and choose the check that would expose it. Reuse documented checks
while their assumptions, inputs and implementation still apply. A full document audit
checks all reported quantities and citations; a local change checks the affected claims
and their dependencies. Unchecked observations may be kept, marked provisional; they
must not gain authority by being repeated.

Identify the audit actually requested. An editorial or navigation revision checks
preservation, logical qualifications and evidence routes; it does not freshly certify
every scientific result in the archive. Reuse the retained checks, identifying them as
such, and investigate a specific conflict before rewriting its conclusion. A scientific
validation request requires the corresponding derivations, source inspections or numerical
checks. Report these scopes separately. For language editing, compare the changed claims
with the original: check hypotheses, quantifiers, negation, conventions, numerical values,
attribution and uncertainty before treating smoother prose as equivalent. A stylistic
preference is not evidence that a valid statement needs scientific correction.

Checking is separate from producing: use a different route from the one that made the
result. When an audit needs a new derivation, calculation or debugging, do that work
through [aitp-research](../aitp-research/SKILL.md) and return its evidence here. This
skill runs inside [memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle);
opened directly, apply the cycle and reuse context already recovered.

## Read when

| When the task involves | Read |
| --- | --- |
| A model, observable or calculation used to justify a broader conclusion | [Check the inference](#check-the-inference) |
| A derivation or formula | The checks below, and the field's [domain methods](../aitp-research/SKILL.md#domain-methods) for its conventions |
| Numbers in a note, table, figure or paper | Their raw outputs and run reports, located through [memory](../aitp-memory/SKILL.md) |
| A numerical result, a benchmark or a code change | [Computational work](../aitp-research/references/computational-work.md) |
| References and attributions | [Literature](../aitp-research/references/literature.md) |
| A research note being reviewed or prepared for sharing | The checks relevant to its claims below; sharing alone does not request a manuscript or PDF |
| A requested paper draft, manuscript revision or TeX/PDF deliverable | [Manuscript handling](../aitp-writing/references/manuscripts.md) |
| Reviewing a manuscript's science and argument | [Manuscript review](#review-a-manuscript) |

## Check the inference

When the claim goes beyond the object derived or measured, name both objects
with their backgrounds, normalization, regime and limits as relevant. Locate
the step connecting them. Is it a definition, a proved relation, a controlled
approximation, a hypothesis or an analogy? Check its conditions at this use.

Look for a case where the calculation stays correct and the conclusion fails.
For example, two models can have the same excitation energies and different
matrix elements. Agreement of spectra alone leaves a response undetermined.
If a proposed check assumes the target or fits a free factor to it, identify
that dependence and seek an independent prediction.

Report what follows, what remains conditional and what evidence could close
the gap. If this changes a premise, [trace affected uses](../aitp-memory/references/topic-tree.md#trace-a-changed-claim)
within scope. For a question about validity, stop with the verdict unless the
researcher also wants a new route or further work.

## Check a derivation

Distinguish an independent derivation from consistency checks. Re-derive a decisive step
by a route that does not copy the original, such as another gauge, basis or order of
operations, or a numerical evaluation. Dimensions and units, symmetries, limiting and
special cases, sum rules and small explicit examples test specific failure modes; they do
not prove the general claim. Record which steps were re-derived, which were only checked
for consistency, which results were imported from a source, and what remains unchecked.
A check that cannot fail does not count.

## Trace the numbers

Follow each reported number in scope to the file that produced it, and recompute any derived
difference, ratio or percentage. Confirm that units, normalization and conditions
match the text. Mark each number as traced, mismatched (with both values and both
locations) or untraceable. Correct a number only from its source; otherwise flag it.

For copied or [remote evidence](../aitp-memory/references/cloud-storage.md),
trace the run ID, input revision and bytes actually inspected. If raw verification
needs missing data, [retrieve the matching evidence](../aitp-cloud-storage/SKILL.md#when-to-use-google-drive)
within scope. If only a summary is accessible, verify its internal arithmetic
and leave raw reproduction open. A verified transfer can preserve an incorrect
calculation exactly.

## Verify references and attributions

Check each reference's authors, title, journal, volume, pages, year and DOI against the
publisher's or Crossref's record, and check that the cited passage supports the claim
attributed to it. A real paper cited for a claim it does not make is an error.

## Test claims against their evidence

When a premise changes, find the first step using it and follow its dependent
numbers, figures and claims. Preserve checks of unaffected steps. Two pipelines
reading one wrong preprocessing output can agree exactly. Test the shared
operation against a small independent input. For example, identical orbital
labels do not guarantee identical projector frames. Check the parent space,
actual projection, spin channel and weights before interpreting a difference.

Compare each claim's strength with what was shown. Agreement between codes that share an
approximation is not validation of that approximation, a finite-size trend is not a
limit, a theorem under stated hypotheses does not establish that those hypotheses describe
the physical system, and a passed test is not physical validity. Qualify a claim where it
reaches further than its evidence.

## Review a manuscript

Keep scientific validity and narrative adequacy as separate judgments; neither is
evidence for the other. Use the scientific checks above for the claims in scope.
For the narrative, reconstruct from the draft what the reader is asked to conclude
and how each section contributes. Use writing's
[argument design](../aitp-writing/references/manuscripts.md#scientific-argument-design)
and [reverse outline](../aitp-writing/SKILL.md#revise-the-argument-as-a-whole), without
silently repairing missing steps from expert knowledge. The
[exposition passes](../aitp-writing/references/exposition-review.md) check claims,
equations, notation, transitions, positioning and placement, and give the form of a
referee-style report.

Check whether the motivation poses the question the body answers, definitions and
equations have a visible purpose, distinct approaches are connected, and the abstract
and conclusion retain the actual hypotheses and limits. An internally consistent
account can still rest on an unsupported physical identification. A sound derivation
can still be unusable for its intended reader.

For each material finding, give the location, the failed inference or reader need,
its consequence and the smallest adequate correction. Distinguish a scientific error,
a missing explanation and an editorial preference. Preserve a correct subresult when
rejecting a broader interpretation; identify an objection that remains open without
claiming it refutes the result. Already effective organization needs no rewrite.
Report what requires research separately from what editing can repair, and state what
was not checked. A whole-manuscript review also checks the promises in the title and
abstract; a local review does not certify the rest of the paper.

## Report

List what was checked, what failed with exact locations, what could not be checked and
why, and what must change before the result is relied on. For changed research notes,
check both directions: the main claim reaches evidence that actually supports it, and a
changed supporting conclusion is reflected in its maintained parent and other known uses.
A passing link checker establishes neither of these semantic relationships. For an assessment request,
return the findings without revising the artifact. When revision is in scope, fix an
error at its source and correct the passages that depend on it, following memory's write
rules: a qualification or correction beside the claim, substantial check evidence in the
derivation or report that owns it. A clean report is short, but the checks must have been
done.

## Commission a second read

For a consequential claim about to carry a decision, opening, report or manuscript, reuse
a qualifying independent check or commission one within the researcher's authorization.
While it is outstanding, the opening may report the candidate result, the checks actually
performed and what still needs independent review. Dependent conclusions stay provisional.
A different calculation in the same session can test the physics. Record who did it.
For a broader document review, choose a second reader when the task warrants it.
Write a reviewer prompt that stands on its own:

- the reviewer's role and field, the document's intended reader, the files to read with
  their versions, and the question the document must answer;
- what to look for: scientific errors, logical gaps, unsupported claims, and for a
  teaching note, steps a reader at the stated level could not follow;
- that every finding needs a location (section, equation or page), a reason and a
  severity: blocking, important or minor;
- what to avoid: generic praise, rewriting the document, and style preferences
  presented as errors.

For a reader-use test, apply [learning's artifact-only review](../aitp-writing/references/learning.md#use-feedback-and-review-to-improve-the-next-passage):
check what the document enables without the writer's conversation or answer key. A
scientific reviewer can then inspect original sources and calculations. Keep the two
scopes separate; neither replaces the process review of what was actually done.

The [independent reader](../../agents/aitp-reader.md) runs these reads without the
conversation. In claim mode it receives a claim's statement, conventions and conditions, not
its derivation, and checks it by its own route: a small explicit case, a limit, or a script it
runs outside the research tree, chosen so that a plausible wrong formula would fail. Require
this independent check before relying on a consequential claim in the opening, report or
manuscript, and to resolve a disagreement between sources. A team's earlier review
qualifies when the reviewer worked from the premises independently of the primary
derivation and the recorded evidence covers the same claim, inputs, assumptions and scope.
Cite that check at its owner. Recheck the affected part when a premise or conclusion
changes. If the reviewer helped construct a correction, obtain an independent check
of the correction before relying on it. When verdicts are compared with an expected answer, that answer must
state the full decisive evidence, not only the conclusion; otherwise a reader that reaches
the right conclusion by a wrong route passes. The main agent writes any check script that is
kept, beside the claim's derivation, and records the reader's verdict there in one line.
In Codex, which does not load plugin agents, start a subagent with `fork_turns="none"`, tell
it to follow the reader file, and give it the mode and that mode's inputs only.
On Gemini hosts with the local OpenAI Codex CLI (such as Google Antigravity), you can
also commission a cross-model independent claim check or adversarial review via
[aitp-codex-collaboration](../aitp-codex-collaboration/SKILL.md) using read-only ephemeral
execution (`-s read-only --ephemeral`, preferring `-p aitp-theory` when configured); give it
only the claim, conventions and premises when independence is required.

For research records, follow [memory's review procedure](../aitp-memory/references/process-review.md#launching-the-reviewer-by-host)
for the [AITP reviewer](../../agents/aitp-reviewer.md). Audit a session against its
log. Before applying a substantial main-note restructuring or migration, require
independent preservation review of the baseline, prepared version and inventory.
That comparison alone needs no session log. If unavailable, report it as pending.

For a document review, give the reader only the document and its sources.
Keep your own expectations out of the prompt. Record honestly how independent the read was: which model read it, whether it
could see other files, and whether it shared the author's model. A re-read inside the same
session is not an independent read. For a second round, supply the earlier findings and
the response, and ask the reviewer to re-derive the core formulas and check each claimed fix.

## Assess another model's review

Check every finding against the document and its sources before accepting it. Mark each
as valid, partly valid, invalid, out of scope, or unresolved pending specified evidence,
with the evidence for that decision; for an unresolved finding, name what cannot yet be
relied on.
A reviewer can be confident and wrong; agreement between models is not verification.
Watch for over-design as well: a suggestion whose cost or added complexity exceeds what it
fixes can be declined with a reason.

For an assessment request, such as whether a review is sound or over-designed, return
the triage without revising the document. When revision is in scope, answer each finding
by its number (what changed and where, or why nothing changed), revise, and check that the
revision did not break the passages that depend on it. Keep the review and the response as
supporting files only when requested or when they record reasoning needed later; otherwise
the reply is enough. Update the main note's opening whenever its answer, method, decisive
conditions, limitation or scope has become inaccurate, and the owning Current work entry
when a next step changed. Check that each summary keeps the qualification of what it
summarizes: the opening against the account, the account against linked evidence, and a
parent's use against its branch.

Stop when the blocking and important findings are resolved or deferred with a stated
reason. A deferred finding keeps its consequences: state what it leaves unestablished.
Another round is warranted when the revision was substantial or a resolution is disputed.
