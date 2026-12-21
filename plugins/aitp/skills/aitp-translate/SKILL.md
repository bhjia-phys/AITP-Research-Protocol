---
name: aitp-translate
description: Faithfully translate physics papers, lectures, appendices, supplemental materials or selected reading slices for literature study without losing technical qualifiers, equations or cross-references. Use only when the researcher asks for a translation or bilingual study edition (Markdown or single-column lecture-note PDF).
---

# Translate a source without losing its physics

Activate this Skill only when the researcher explicitly requests a translation
or a standing workspace agreement enables one. Ordinary literature search,
skeleton mapping, close reading and conceptual Q&A stay directly in the
primary source. This Skill runs inside
[memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle); reuse
the topic context and reading record already recovered.

Match the deliverable to the request:

- **Passage or reading-slice translation** (for example, a dense prose
  argument or the core pages scheduled in a study plan): translate directly in
  the reply, the source reading, or a supporting note in `notes/` without
  imposing a full TeX build.
- **Full 1:1 study edition** (complete paragraph-by-paragraph translation
  covering title, abstract, main text, footnotes, captions, appendices and
  covered Supplemental Material): deliver KaTeX-ready Markdown, a single-column
  lecture-note PDF, or both as requested.

Read the existing paper map in
[shared knowledge](../aitp-memory/references/shared-knowledge.md#keep-source-readings-usable)
and check active
[topic notation](../aitp-writing/SKILL.md#check-topic-notation-before-drafting)
once before translating so symbols and terms match the study thread. Pin the
exact source edition (`arXiv:XXXX.YYYYYvN` or journal DOI).

**Source fidelity priority:** prefer raw `.tex` source (an arXiv source
archive or `arxiv-latex` sections, together with `.bib`/`.bst`/`.bbl`, figure
assets and supplemental `.tex`) over PDF text extraction so subtle signs,
hats/bars, custom macros, footnotes and macro definitions survive intact. Fall
back to a verified stored PDF (such as a Zotero `file-url` or local
`references/` copy) only when `.tex` source is unavailable, and state
explicitly that formulas were reconstructed from the PDF.

## Read when

| When the task involves | Read |
| --- | --- |
| Chinese physics and geometry terminology disambiguation or removing translationese | [Chinese physics glossary](references/chinese-physics-glossary.md) |
| Full-paper 1:1 block splitting, Supplemental Material merging, single-column XeLaTeX lecture-note PDF layout, or KaTeX Markdown conversion | [TeX and Markdown pipeline](references/tex-and-markdown-pipeline.md) |
| Automated structural parity, omission, calque, TeX `.log`, PDF bounding-box overlap, and Markdown checks | [Translation checker](scripts/check_translation.py) |
| Finding or archiving primary papers, editions, Zotero attachments, or `.bib` records | [aitp-literature](../aitp-research/methods/literature/aitp-literature/SKILL.md) |
| Interactive study, filling omitted derivations, or resuming after translation | [aitp-human-learning](../aitp-human-learning/SKILL.md) and [learning from sources](../aitp-writing/references/learning.md) |

## Lock terminology and 1:1 structural invariants

- **Freeze one shared glossary before translating**—mandatory before
  launching parallel chunk or multi-paper workers. On the first technical
  occurrence in each standalone paper, include the original term in parentheses
  (for example, `中文术语（original term）`), keeping standard abbreviations
  (`FQHE`, `FCI`, `CF`, `LLL`, `QGT`, `KS-DFT`, `SPT`, `APS`, `TQFT`); use the
  unified target term thereafter.
- **Preserve epistemic strength and mathematical qualifiers.** Keep domain
  hypotheses, quantifiers, negations, hedging (*it is not quite true that…*,
  *roughly speaking*, *up to a local counterterm*, *up to a sign/phase*,
  *modulo 2*), intentional quotation marks (such as *"parity" anomaly*), and
  context-sensitive distinctions (*canonically* vs. *standardly*; *regulator*
  vs. *regularization*; Chern–Simons *level* vs. energy *level*).
- **Enforce 1:1 paragraph and block correspondence** for full translations. Do
  not merge, split, omit, summarize, or inject external derivations into the
  author's prose. Keep 100% of equations, custom macros, macro-only definition
  blocks (`is_def_only`), `\label`, `\ref`, `\eqref`, `\cref`/`\Cref`,
  `\cite`/`\onlinecite`, `\footnote` counts, and `\includegraphics` targets
  invariant. Translate natural-language connectors inside math
  (`\text{where}`, `\mbox{if}`) only when safe; never alter mathematical
  operators (`\mathrm{Tr}`, `\mathrm{Pf}`, `\mathrm{sign}`, `\mathrm{Spin}`,
  `\mathrm{Pin}`, `\mathrm{ind}`, `\mathrm{diag}`).
- **Flag suspected source slips without silently rewriting them.** When an
  author appears to have an index, sign, spelling, cross-reference, or
  terminology slip (such as writing *exchange-correlation function* where DFT
  requires *functional*), preserve the original expression and append an
  explicit bracketed note (`【译注：……】` or `[Translator's note: ...]`). Never
  place `\label`, `\ref`, `\eqref`, `\cref`, `\cite`, or `\footnote` inside a
  translator's note.

## Validate and run two-pass independent review

For multi-chunk or multi-paper work, keep one lead session as sole owner of
the shared glossary, final assembly and AITP notes while dispatching bounded
chunk or paper workers under
[research teams](../aitp-research/references/research-teams.md).

Run the standard-library checker
[`scripts/check_translation.py`](scripts/check_translation.py) before accepting
an artifact:

- `chunks`: verifies block IDs, verbatim `is_def_only` macro blocks, exact
  label/ref/cite/footnote/figure/equation-delimiter parity, balanced braces
  and environments, translator-note hygiene, omission ratios and calques.
- `tex-log`: audits stabilized XeLaTeX logs for fatal errors, undefined
  references/citations, missing characters, duplicate destinations, float
  overflows and `Overfull \hbox`/`\vbox`.
- `pdf-bbox`: scans rendered PDF bounding boxes (when `pdftotext` is
  available) for margin violations and running-header/body collisions while
  ignoring Private Use Area glyphs and same-baseline inline tokens.
- `markdown`: audits KaTeX Markdown for even `$$` fences, bold formatting
  inside inline math, broken bra/ket braces, unexpanded headings/macros/accents,
  missing image files and `【译注】`/footnote parity against
  `bilingual_map.json`.

Then run **two separate review passes** proportionate to scope (mandatory for
full-paper deliverables):

1. **Pass 1 — Independent scientific and fidelity audit.** Give a fresh-context
   reader (subagent, [`aitp-reader`](../../agents/aitp-reader.md), or an
   authorized cross-model worker) both the source and translation to inspect
   block-by-block for subtle physics meaning shifts, dropped conditions or
   qualifiers, operator or macro corruption, omissions and unflagged source
   slips. If a requested review model is unavailable or out of quota, disclose
   that honestly and use the authorized fallback (or ask)—never claim a model
   performed a review it did not run.
2. **Pass 2 — Native-reader terminology and idiomatic prose pass.** Read the
   target-language text continuously as native physics prose against the
   glossary and calque checklist to remove stiff literalisms without changing
   equations, qualifiers or cross-references, then re-run
   `check_translation.py` and rebuild affected outputs.

## Deliver and reconnect to the reading thread

- For compiled PDFs, verify both a stabilized clean TeX log (`0` undefined
  references/citations, `0` missing characters, `0` float/box overflows) and
  visual or bounding-box inspection of affected pages—running headers, TOC
  transition, tall figures and wide equations. A clean compile log is not
  visual inspection.
- Record the pinned source edition. Whenever pagination differs from the
  original (for example, a single-column 12pt lecture-note PDF or an
  unnumbered titlepage causing `PDF page = printed page + offset`), include a
  **source-to-translation section/page locator map** so co-reading, Zotero
  attachments and Obsidian notes remain anchored to the primary source.
- Keep the original paper as the authoritative library record and `\cite{...}`
  target. Never overwrite original PDFs in Zotero or `references/`; label any
  retained translated file clearly as a study translation with its source
  edition.
- Keep filled derivations, conceptual questions and reader corrections in the
  AITP reading note ([learning from sources](../aitp-writing/references/learning.md)),
  separate from researcher-authored lecture guides
  ([manuscripts](../aitp-writing/references/manuscripts.md)). Resume study at
  the researcher's actual stopping point; a completed translation does not
  establish demonstrated understanding.
