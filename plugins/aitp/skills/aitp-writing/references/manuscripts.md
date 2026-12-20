# Working notes, TeX sources and PDF delivery

Read this for a user-requested paper draft, manuscript revision, or TeX/PDF
deliverable, including a researcher-authorized living lecture PDF. Ordinary
research-note maintenance does not activate this workflow.

Identify the intended source and output before editing an existing manuscript.
Inspect the bibliography, included chapters, figures and build instructions
needed by the change. Resolve competing drafts using the user's selection,
project links and source content; a filename or newer timestamp alone does
not establish which argument is current. Ask only if that choice remains
materially ambiguous.

Preserve annotations, reviewer comments, user edits and unrelated source changes.
Do not silently replace a marked draft with a clean regenerated document.
Keep the main source, chapter files, bibliography and necessary figure assets
together. Correct cross-references after moving material.

A living `research.md` can link an extensive TeX derivation or teaching PDF
without duplicating its text. The note carries the current conclusion and any
consequential correction to the older presentation. If the task also revises
the manuscript, update its dependent claims and captions coherently. Otherwise
leave the historical artifact intact and identify the relevant correction in
the working note. A source edit does not update its compiled PDF automatically.

When the researcher authorizes a living, chapter-by-chapter personal lecture
guide (for example, a modular main TeX file with chapter files and paired
numerical verification figures), keep `research.md` and shared Markdown readings
as the primary working memory without duplicating derivations. **Respect
authorship:** if the guide is researcher-authored (the default for personal
study notebooks), prepare only the compilable TeX/BibTeX scaffold, figure assets
and requested structural stubs; either audit `.tex` passages written by the
researcher or faithfully typeset their own Markdown drafts (fixing TeX syntax,
macros, `\cite{...}`, cross-references and layout without rewriting their
narrative or silently patching scientific errors—identify the failing step or
leave an explicit check comment so the researcher decides the fix). Draft full
agent-authored chapters only when explicitly requested, keeping any AI reference
drafts separate if the researcher later takes over authorship. Preserve earlier
chapters, edits and cross-references, and do not recompile TeX on trivial Q&A or
routine note turns.

## Choosing and producing a manuscript

Choose purpose and reading assumptions before venue typography. A teaching PDF
in JHEP or another journal layout retains its learning target, worked examples
and agreed derivation depth. Use [learning guidance](learning.md); do not compress
it into an expert article merely because the output is LaTeX. Establish whether
it is a companion read beside the original lecture or a standalone account.
In a companion, give precise source locations and explain the intervening steps.
For standalone reading, supply the necessary explanations or an explicit reading
order through included appendices, not unexplained workstation-only links.
Keep prerequisites available before the reasoning that requires them.

When writing a paper from `research.md`, read the whole current argument and the
specific sources needed for the claims selected for publication. Establish the
paper's intended result and audience from the request; ask about consequential
ambiguity before choosing a different scope. Select a coherent supported claim
and organize its exposition, rather than converting every note section literally.
Keep scientifically relevant negative results, assumptions and limitations. Leave
operational run history and speculative future routes in the research memory
unless they serve the paper's argument. A conjecture included in a paper remains
a conjecture. Do not fill a missing proof or result to complete the manuscript.
Use [scientific argument design](#scientific-argument-design) for a substantial new
paper or reorganization; an already coherent passage needs no replanning. The
[paper plan](paper-design.md) gives its steps, the claim–evidence audit and the
phrasing for each claim's status; [venue strategies](venue-strategies.md) organize the
result for its readership.

Read the opening as a new reader: can it explain the physical question, imported
inputs, work established here, decisive conditions and remaining inference?
Synthesize how the results change the answer rather than listing sections.
Distinguish project provenance from publication novelty and from logical status;
an exact candidate-model result may still lack its physical identification.
These are checks on the opening, not its vocabulary: write them as physics, without
phrases such as "supported answer", "imported inputs" or "project provenance".

Translate Markdown source links into the appropriate scientific references,
equation/section references, figures or supplementary material. Inspect linked
derivations before using their results, and preserve attribution and reproducibility
details. Keep the LaTeX source and bibliography in the established manuscript
location. Include needed figures or use stable project-relative paths; a paper
must not depend on unexplained workstation-specific links.

For a later request to update the paper from the note, compare the new scientific
understanding with the existing manuscript and revise all dependent claims while
preserving the author's edits. Record the source note's version briefly in an existing
manuscript README or source comment when needed to avoid confusing drafts: its commit
when the notes are under [version history](../../aitp-memory/references/version-history.md),
otherwise the relevant date. A first manuscript or teaching artifact likewise records the research
state it incorporates in its README or a source comment. Neither document overwrites or
synchronizes the other by default.

Respect an existing venue or format. For a new theory manuscript, the optional
[JHEP starter](../assets/jheppub-note-template.tex) preserves the former Skill's
familiar format; copy [jheppub.sty](../assets/jheppub.sty) and
[JHEP.bst](../assets/JHEP.bst) beside it if needed, preserving their headers.
The starter is a scaffold with neutral placeholders, not a completed paper.
For a computational article, use the requested venue or existing source rather
than forcing a theory template. A Markdown request stays Markdown.

Choose sections for the actual argument. Do not automatically insert a theorem,
an IMRAD structure, a notation inventory or a long overview. Do not invent
author information, affiliations, email addresses or publication identifiers.
Use inspected primary sources for technical attributions and verify new
bibliographic metadata before treating it as complete. When Zotero Desktop or
INSPIRE tools are available, populate and synchronize the manuscript's `.bib`
file through the [multi-plugin citation workflow](../../aitp-research/references/literature.md#export-citations-and-audit-bibliographies)
(`zotero` `cite` / `export-bibtex` / `sync-bib`, paired with `inspirehep`
`get_bibtex` when `JHEP.bst`-compatible `eprint` and `doi` fields are needed)
rather than hand-typing entries from memory. Cite the original sources for
the methods a calculation uses; the field's
[domain methods](../../aitp-research/SKILL.md#domain-methods) list standard ones. Before
sharing, check numbers, derivations and references with
[aitp-verify](../../aitp-verify/SKILL.md), and run `citation-checker` +
`citation-check-viewer` when an automated metadata and claim-entailment audit is
warranted.

When PDF output is requested, use the project's build command and engine.
Compile in a way that preserves prior deliverables; rerun bibliography and
reference passes until they stabilize. Check unresolved citations/references,
missing figures and meaningful layout warnings. Inspect rendered pages affected
by the edit, including dense equations, captions and tables; inspect more broadly
when the layout changes globally. A clean log is not visual inspection.

Deliver the actual source/PDF paths and state what was compiled or inspected.
If an unavailable dependency prevents a build, report that limit precisely
without presenting an older PDF as the newly edited result. Do not compile
every linked manuscript merely because a research-memory paragraph changed.

## Scientific argument design

Apply writing's [argument organization](../SKILL.md#organize-by-what-establishes-the-answer)
to the intended paper. Work privately unless an outline is requested; this is not
a questionnaire, a separate maintained document or a fixed section template.

Make the motivation specific: what physical distinction, unexplained mechanism,
limitation or mathematical question matters, and what would knowing the answer
change? Explain why the available description does not settle it. A classification,
precise calculation or useful negative result need not be dressed as a paradox.
Separate the question that motivated the work from the answer it actually reached.

Trace the proposed central result through its indispensable inferences. Give each
calculation, theorem, example and numerical comparison its actual role: establishing
a step, discriminating explanations, testing an implementation, revealing a mechanism
or delimiting a claim. Consider the strongest plausible objection or alternative
explanation that the supplied evidence leaves alive. If the chain does not reach the
proposed result, locate the missing inference and narrow the claim; a better outline
cannot supply it. Further investigation belongs to research within its agreed scope.

Choose the section order from these relationships and the reader's prerequisites.
When several approaches are retained, explain why each is introduced, what it makes
accessible and how it bears on the same question. Distinguish a proof dependency from
a pedagogical example, an independent check or an alternative viewpoint. A failed
route belongs when its failure teaches a necessary limitation; chronology alone does
not earn it a section. Do not invent a logical necessity or a historical motivation
for a choice whose reason is unknown. A source can explicitly motivate several valid
organizations; the author's chosen order is not a universal rule.

Check internal coherence as well as local correctness. Does the reader meet the same
model, observable, conventions and assumptions in the introduction, derivation, figures
and conclusion, or are changes explained? Does each claimed connection actually have
an argument? State the conditions of a result where it is used; a later caveat cannot
repair an earlier unqualified claim. Self-contained means that the decisive reasoning
is followable from the agreed prerequisites and explicit imported results, not that
every background theorem must be proved. Internal consistency alone does not establish
physical validity.

Use the [reverse outline](../SKILL.md#revise-the-argument-as-a-whole) on the resulting
draft, then align the title, abstract and opening with what it establishes. For a
requested review, use [manuscript review](../../aitp-verify/SKILL.md#review-a-manuscript)
and the [exposition passes](exposition-review.md).
