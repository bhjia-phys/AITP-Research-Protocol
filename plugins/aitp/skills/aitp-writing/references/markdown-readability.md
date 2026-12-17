# Markdown notes that remain readable

Use these defaults for new and revised passages in research, derivation and reading notes. Follow explicit project or researcher conventions first, including a required line width or a reader's math syntax. Preserve existing YAML properties, identifiers, anchors and link conventions. A formatting pass should leave the claims, qualifications and attribution intact.

## Give the reader control of line width

Write each ordinary prose paragraph on **one source line**. Leave one blank line between paragraphs. Start a new paragraph when the reasoning changes direction. Keep short groups of related links together with meaningful labels and their source locators.

A fixed column can break a sentence or strand a link separator in readers that display source newlines.

```md
The authors halve the time per iteration at fixed basis size. They
do not report the number of iterations to convergence.

[Method](method.md)
· [Timing data](timings.md)
```

Let the window determine the wrap. A new inference deserves its own paragraph.

```md
The authors halve the time per iteration at fixed basis size. They do not report the number of iterations to convergence.

We therefore cannot infer the total speedup from these timings alone.

[Method](method.md) · [Timing data](timings.md)
```

Keep meaningful breaks in lists, tables, block quotes, code, frontmatter and multiline equations. Preserve intentional hard breaks and quoted source formatting. Never join lines across block boundaries.

## Choose a form that shows the reasoning

- Develop a physical explanation in prose. Distinguish what the authors report from what we infer. A short paragraph or a few bold words can draw attention to a decisive result.
- Use descriptive headings in sequence, nesting a subsection one level below its parent. Give an open question its own subsection when the reader will need to return to it. Let the argument determine the sections.
- Number steps when order matters. Use bullets for independent assumptions. Keep indentation consistent and align nested content under the parent item's text.
- Compare methods or benchmark values in a table when the columns share a clear meaning. Label units and conditions, align comparable numbers and explain the physical implication in prose. A figure can show a trend more clearly than a wide table.
- For a derivation, introduce the quantity with inline math (`$...$`), set the decisive step between `$$` lines with a blank line outside each delimiter, then explain what follows. Keep [equation and citation conventions](citations.md) for numbering and cross-references.

```md
If each of the $N$ iterations takes time $t$, the time spent iterating is

$$
T = N t.
$$

Halving $t$ halves $T$ only if $N$ stays fixed.
```

## Keep the note portable

Prefer ordinary Markdown and descriptive links. In an established Obsidian vault, an occasional callout can make a question easy to find. Keep the meaning clear in a plain block quote too. Leave a continuous derivation uninterrupted.

```md
> [!question] What remains unmeasured?
> How many iterations does each method need at the same tolerance?
```

Before handing over the changed passage, check for stray line breaks, split links and displays that run into prose. If preview is available, try a narrow and a wide view. Check that the note still makes sense without the chat.
