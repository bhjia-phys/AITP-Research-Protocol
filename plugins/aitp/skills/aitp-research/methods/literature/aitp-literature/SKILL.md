---
name: aitp-literature
description: Investigate theoretical and computational physics literature, recorded lectures and seminars across discovery, chosen library management, source reading and citation auditing. Orchestrate Zotero Desktop with arXiv-LaTeX, INSPIRE-HEP, OpenAlex/arXiv search and citation-checking plugins when available.
---

# Literature research for a physics question

Start with the claim or decision the literature must settle. For topic work, use
the [AITP research cycle](../../../../aitp-memory/SKILL.md#the-research-cycle) to
recover the owning question and existing readings. Name the conditions that make a
result applicable. Depending on the question these may include the Hamiltonian,
observable, boundary condition, ensemble, approximation or order of limits.

When literature and bibliography plugins are installed on the host, coordinate
them across three connected stages—**finding**, **archiving & reading**, and
**citing & auditing**—while falling back cleanly to local files, direct arXiv/DOI
queries or an authorized browser whenever a specific plugin is absent
([detailed provider and Zotero workflows](../../../references/literature.md)).

When the researcher connects their library to a knowledge collection, see the
[optional Zotero and Obsidian example](../../../../aitp-memory/references/zotero-obsidian.md).
Reuse the existing reading. On a requested paper reading or explanation,
or a source used for a research inference covered by the agreement,
apply the workspace's agreed filing and linked-note choices independently.
A specific request takes precedence. Search candidates, metadata lookups
and read-only tasks do not trigger automatic writes. Without an agreement
or explicit request, leave the library unchanged. For automatic filing or
notes follow [the reading workflow](../../../references/literature.md#apply-the-reading-agreement).
Before detailed discussion, check the selected originals, complete and verify
the agreed filing, then update and check the linked notes. For a survey,
limit this to the papers selected under the agreement. Open the discussion
at a decisive passage and explain how it bears on the research question.
Report any missing original or link while continuing from available evidence.

## 1. Find the evidence (multi-plugin discovery)

- **Check the chosen library and shared readings first.** Before
  issuing external network searches, check existing readings in the
  [shared knowledge collection](../../../../aitp-memory/references/shared-knowledge.md#keep-source-readings-usable)
  and the chosen library. For Zotero query local Zotero Desktop (`zotero` skill: `status` $\to$ `search` /
  `collections`) when available. Reuse an already filed edition, its Zotero
  `itemKey`, exported `bibtexKey`, and stored PDF attachment (`children` /
  `file-url`). For identifiers use `qmode=everything` on the local API
  and cross-check title and authors before filing. The default search
  can miss an existing arXiv ID. If a needed edition lives in an agreed project mirror,
  [read that copy](../../../../aitp-cloud-storage/SKILL.md#when-to-use-google-drive)
  when absent locally. A Zotero filing request alone does not request a Drive upload.
- **Route external discovery by physics domain and metadata need:**
  - *High-energy, QFT, mathematical and theoretical condensed-matter physics
    (`inspirehep` MCP / skill):* Use `search_papers` (including SPIRES fielded
    syntax), `get_paper_details` (journal publication record, citation counts
    excluding self-citations), `get_citations` (`citing` and `cited_by` trails),
    and `get_bibtex` (canonical `Author:YYYYxxx` `texkey`s). Check INSPIRE's
    coverage boundary before interpreting a zero-hit query in pure materials or
    electronic-structure engineering.
  - *Preprints, version history and category feeds (`arxiv-latex` `search_papers`
    or `literature-search-arxiv`):* Locate preprints across `cond-mat`, `hep-th`,
    `quant-ph` and adjacent archives, inspect `v1`/`v2` revision dates, and pin
    the exact version read.
  - *Broad condensed-matter, materials, chemistry and cross-disciplinary records
    (`literature-search-openalex`, Crossref, publisher pages, or
    [Scholar Labs / Google Scholar](../../../references/literature.md#search-google-scholar-for-technical-questions)):*
    Resolve formal journal DOIs, author disambiguation, open-access locations,
    and questions phrased in different terminology. Keep unpublished material out
    of external queries.
- With an open question, search the distinctive model or mathematical object and
  the observable or diagnostic as separate terms. If a broad search over-ranks
  adjacent models, query each model separately using title or abstract fields,
  and combine subject queries with backward references and forward citations of
  the closest seeds.

For a broad survey, include useful teaching and experimental perspectives.
When recordings are requested or can clarify a step, [trace a recorded
talk](../../../references/literature.md#trace-a-recorded-talk) alongside the
papers. A known citation or a narrow equation check can go straight to its source.

## 2. Trace prior work for a single step

Describe the step by its inputs, operation and output. State which conditions
must match for a precedent and which can vary. This can be narrower than finding
the same research result: a derivation, implementation or numerical test may
already exist inside a paper whose title describes a different problem.

For a prospective central contribution, distinguish the origin of the operation
from the novelty of its application or physical consequence. A construction
suggested in conversation can still have a precedent under a different name.

Search for the operation and its mathematical objects as well as its name. Try
an equivalent formulation or older terminology, using public terms for the query.
If useful, hold the operation fixed and widen the model or application. Follow a
close paper's method citations backward and its later uses forward. Inspect the
equation, proof, supplement or code that shows what was done. Resolve a claimed
equivalence by mapping the inputs, operation and output under stated assumptions.

Say whether the source carried out the step under matching conditions, carried
out a transferable variant, or only proposed or mentioned it. Give the exact
locator and the decisive match or difference. For a negative search, keep the
search boundary and any inaccessible source explicit. Priority claims require
separate evidence about the publication or preprint chronology.

## 3. Archive in Zotero and read the primary source without loss

- **For Zotero users.** When the request or agreement selects Zotero filing, file papers
  and PDFs into a clear collection/subcollection tree in Zotero
  ([Zotero library workflow](../../../references/literature.md#use-zotero-as-the-persistent-literature-library))
  rather than copying duplicate binary PDFs into every AITP topic and branch
  folder. Deduplicate by DOI and unversioned arXiv ID before writing: cross-file
  existing Zotero items into new topic subcollections rather than creating
  duplicates, attach verified PDFs (reading back `children` / `file-url` to
  distinguish stored files from bare URL bookmarks), and preserve both published
  journal metadata and the preprint version read. Download missing open-access
  full texts via direct arXiv PDF/TeX routes or `paper-finder` when needed for
  Zotero attachment or offline verification.
- **Choose the highest-fidelity reading tool for the passage:**
  - *Mathematical derivations, indices, signs and macros on arXiv (`arxiv-latex`
    MCP):* Prefer `list_paper_sections` + `get_paper_section` (or
    `get_paper_prompt` for short letters) to read flattened raw `.tex` source
    directly without PDF OCR corruption.
  - *Published editions, figures, captions and stored Zotero PDFs (`zotero`
    `children` + `file-url` / `fulltext`, PDF/image inspection, or
    `paper-processing`):* Resolve the local PDF path directly from Zotero via
    `file-url` to inspect rendered pages and figures in place; use
    `paper-processing` when decomposing multi-panel figures, dense tables or
    supplementary `.xlsx`/`.csv`/`.zip` archives.
- Locate the exact equation, figure, theorem, appendix or code version, and
  compare the published hypotheses and conventions with the current problem
  ([reconstructing a method](../../../references/literature.md#reconstruct-a-technical-method);
  [synthesis across sources](../../../references/literature.md#synthesize-several-sources)).
  Use [aitp-verify](../../../../aitp-verify/SKILL.md) before relying on a new or
  disputed consequential attribution or inference.
- **When a translation is explicitly requested:** use
  [aitp-translate](../../../../aitp-translate/SKILL.md) for a passage,
  reading slice or full study edition. Prefer raw arXiv `.tex` source over PDF
  OCR, keep the original PDF as the authoritative library attachment and
  `\cite{...}` record, and link any retained study translation with its
  pinned source edition and locator map.

## 4. Cite cleanly and leave a usable research record

- Answer the original question at the strength supported by the checked evidence.
  Keep the version read, the DOI or arXiv ID, and the exact section/equation
  locator beside the claim. A local source map can also link a verified Zotero
  item or PDF page. Keep the parent item key, the attachment key and the
  citation key distinct.
- Put reusable skeleton maps and step-level close readings in the shared
  knowledge collection (`papers/<id>.md`) and topic-specific syntheses in the
  owning `research.md` or supporting notes.
- Only when creating or substantially revising a Markdown reading note, follow
  [aitp-writing's Markdown readability guide](../../../../aitp-writing/references/markdown-readability.md).
  Preserve the library's existing metadata and linking conventions. When
  translating a source's symbols into a topic's notation, first
  [check the definitions](../../../../aitp-writing/SKILL.md#check-topic-notation-before-drafting).
- **Sync `.bib` files and audit manuscript citations**
  ([exporting and auditing citations](../../../references/literature.md#export-citations-and-audit-bibliographies)):
  for LaTeX or JHEP manuscripts, maintain `references.bib` via `zotero`
  (`export-bibtex`, `sync-bib`, `cite`) paired with `inspirehep` `get_bibtex`
  when canonical `Author:YYYYxxx` keys and `eprint`/`doi` fields are needed; when
  auditing a manuscript's bibliography or checking attributed claims against cited
  papers, pair `aitp-verify` with `citation-checker` and `citation-check-viewer`
  where installed.
