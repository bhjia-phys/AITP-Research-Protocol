# TeX and Markdown pipeline for full 1:1 study translations

Use this runbook when building a full paragraph-by-paragraph study edition
(single-column XeLaTeX lecture-note PDF, KaTeX-ready Markdown, or both) with
[`aitp-translate`](../SKILL.md). Short passage or reading-slice translations
need none of this machinery.

## 1. Source bundle normalization and 1:1 block splitting

1. **Unpack the complete source bundle.** Collect the main `.tex` file,
   `\input`/`\include` fragments, `.bib`/`.bst`/`.bbl` files, figure assets,
   and any Supplemental Material `.tex`. Keep original source files read-only.
2. **Pre-generate standalone bibliography entries** when only `.bib` and `.bst`
   are supplied: extract cited keys in order of appearance, write a minimal
   `.aux` file (`\citation`, `\bibdata`, `\bibstyle`), run `bibtex`, and keep
   the generated `thebibliography` block verbatim as a tail file.
3. **Split deterministically into JSON blocks** using a stable sequential ID:

   ```json
   [
     {"id": "b0001", "is_def_only": true,  "en_tex": "\\newcommand{\\foo}{\\bar}"},
     {"id": "b0002", "is_def_only": false, "en_tex": "We consider a single Chern band..."}
   ]
   ```

   Mark pure macro blocks (`\def`, `\newcommand`, `\renewcommand`,
   `\providecommand`, `\DeclareMathOperator`) with `"is_def_only": true` so
   workers preserve them verbatim rather than translating or dropping them.
4. **Merge Supplemental Material safely.** Separate main text and supplement
   with `\clearpage`. Guard duplicate macro definitions. Prefix supplemental
   counters (`equation`, `figure`, `table`, `section`) and their `hyperref`
   anchors (`\theHequation`, `\theHfigure`, `\theHtable`, `\theHsection`) with
   `S` (for example, `S1`, `S2`) so cross-references and PDF bookmarks never
   collide with the main text.

## 2. Single-column 12pt XeLaTeX lecture-note PDF

A single-column 12pt reading layout keeps dense equations and CJK prose
legible beside the original two-column journal PDF.

- **CJK and geometry baseline:** Load `ctex` (`[UTF8,fontset=none,heading=true]`
  with installed serif/sans/mono CJK fonts such as Noto CJK, or platform
  defaults) and `geometry` with explicit header room
  (`headheight=15.5pt, headsep=20pt`).
- **Prevent running-header / body-text overlap:** Strip or neutralize legacy
  source layout declarations (`\headheight 0 cm`, `\headsep 0 cm`,
  `\topmargin`, `\textheight`, `\textwidth`, and REVTeX `\twocolumngrid`,
  `\onecolumngrid` or `widetext`). Define explicit `fancyhdr` styles (`main`,
  `tocpage`, `plain`). Immediately after `\tableofcontents`, emit:

  ```latex
  \clearpage
  \pagestyle{main}
  \markboth{正文}{正文}
  ```

  This prevents `fancyhdr` v4+ from overlapping the first body line or bleeding
  the table-of-contents header (`目录`) onto unsectioned opening pages.
- **Macro and localization shims:** Provide safe defaults such as
  `\providecommand{\acknowledgments}{\section*{致谢}}`,
  `\providecommand{\onlinecite}[1]{\citenum{#1}}`, and
  `\providecommand{\vr}{\vec{r}}`. When the paper uses `cleveref`, localize
  `\crefname`/`\Crefname` (`式`, `图`, `表`, `节`).
- **Prevent float and equation overflows:** Pair `flafter` and
  `[section]{placeins}` with height caps on tall or multi-panel figures
  (`width=...,height=0.72\textheight,keepaspectratio`) to eliminate
  `Float too large for page`. Wrap overly wide single-line display equations
  using `split` or `aligned` without altering any mathematical token.
- **Compile until stable and record pagination offset:** Run XeLaTeX enough
  passes for `\tableofcontents`, `\ref`, `\eqref`, `\cref` and `\cite` to
  converge. Whenever an unnumbered titlepage precedes page 1, record the exact
  mapping (typically `PDF physical page = printed page + 1`) so study guides,
  Zotero links (`?page=N`) and source locators stay unambiguous.
- **Verify log, bounding boxes and rendered pages:** Run
  `check_translation.py tex-log` and `check_translation.py pdf-bbox`, then
  visually inspect representative rendered pages (titlepage, TOC transition,
  opening body page, tall figures, dense equation pages and supplement start).
  A clean TeX log alone does not establish clean visual layout.

## 3. KaTeX and Obsidian Markdown companion

When converting assembled translated LaTeX into a Markdown study edition:

1. **Resolve cross-references and citations from compiled outputs.** Parse
   `\newlabel` entries from `.aux` (skipping `@cref` duplicates) and parse
   `\bibitem` entries from `.bbl`/bibliography TeX in order. Expand custom
   paper macros before emitting MathJax/KaTeX equations.
2. **Use a balanced-brace scanner, never shallow regexes.** Handle nested
   braces in `\bra{...}`, `\ket{...}`, `\bm{...}`, `\vec{...}`, `\emph{...}`,
   `\textbf{...}`, `\mathrm{...}`, `\mathsf{...}` and `\textrm{...}` so
   nested expressions such as `\ket{\mathsf{L}}` keep intact delimiters and
   Markdown `**bold**` never leaks inside `$...$`.
3. **Order transformations safely:**
   - Convert mid-block `\section`, `\subsection` and `\subsubsection` headings
     *before* stripping redundant plain grouping braces `{...}`.
   - Strip `\urlprefix` before converting `\url{...}`.
   - Remove editorial tracking macros and `\href@noop`.
   - Decode LaTeX accent commands (`\'e` → `é`, `\"o` → `ö`, etc.).
   - Collapse multiline inline `$ ... $` spans onto single lines so Markdown
     math renderers parse them reliably.
   - Normalize `\[...\]` and multi-column `eqnarray` blocks into standalone
     `$$` blocks with blank lines above and below.
   - Preserve titlepage translator notes (`【译注：……】`) and convert footnotes
     to standard Markdown `[^N]` references and definitions.
4. **Render vector figures cleanly.** Convert `.pdf`/`.eps` figure assets to
   crisp PNG (e.g., 200 DPI) in a companion subfolder so Markdown viewers
   display them directly without broken links.
5. **Run automated Markdown checks:** Execute
   `check_translation.py markdown <out.md> --bilingual-map <bilingual_map.json>`
   to verify even `$$` fences, zero stray macros or raw accents, valid local
   image paths, exact `【译注】` count parity and footnote parity.
