# From a paper to two research questions

Use the workspace's established reading workflow when a task depends on a
paper, its derivation or a cross-topic use. Follow the relevant links during
context recovery. Use a read-only library lookup when the source needs
identification or an edition check. Skip unrelated tasks and already
settled lookups. A lookup alone requests no edits or app launches.
Adapt this example to the folders and tools already in use. With no apps,
ordinary Markdown links and a versioned source locator are enough. With Zotero
alone add the library route. With Obsidian alone view the same notes.

For installation or connection problems, see the
[Obsidian setup and checks](../../aitp-initial/references/obsidian-codex.md)
for ZotLit and Codex via Claudian.

## Maintain the reading graph

Use the workspace's index and ordinary links. From the question, explain
what a [paper map](shared-knowledge.md#keep-source-readings-usable) supports
or limits. Link the relevant step to the prerequisite or implementation.
Keep the reason next to each link. A backlink already exposes the reverse
direction. Add a return link only where the reader gains a useful route.

- Keep relative Markdown links across workspace folders. Inside one vault
  [internal links](https://help.obsidian.md/links) also support Wiki syntax.
  Use paths to distinguish duplicate names. An alias is a display or search
  aid. Never infer a citation from a tag, folder or unlinked mention.
- In Obsidian start with [Backlinks](https://help.obsidian.md/plugins/backlinks)
  and a one-hop [local graph](https://help.obsidian.md/plugins/graph). Expand
  a second hop to find prerequisites. Use a Base for missing locators or
  reading status. A vault cannot see incoming Markdown from outside its root.
  Check those links in the workspace graph or source notes.
- If already available, [ZotLit](https://zotlit.com/) can match a parent
  record. [Breadcrumbs](https://github.com/michaelpporter/breadcrumbs) can
  visualize named relations in a vault with typed fields. Keep inferred edges
  separate from evidence. [ExcaliBrain](https://github.com/zsviczian/excalibrain)
  offers a neighbourhood view for users of Dataview and Excalidraw. These
  tools are optional. Do not install dependencies to read a paper.
- Verify the target, heading and edition. Distinguish an index-only paper
  from one used in research. Report ambiguous links and partial scans.
  A graph check cannot verify PDF contents or the scientific inference.

## Follow one argument

Suppose a reader asks why a two-band model can saturate the determinant
bound without being ideal. Start with the relevant topic and its existing
[shared readings](shared-knowledge.md#keep-source-readings-usable). Search for
the paper by identifier, authors and aliases before creating a map.

1. **Locate the passage.** Cano and Wang, [arXiv:2606.05496v1, §7.1, PDF
   p. 25](https://arxiv.org/pdf/2606.05496v1#page=25), Eqs. (70)–(74), compare
   the determinant and trace bounds. Check [Eq. (4)](https://arxiv.org/pdf/2606.05496v1#page=4)
   for the curvature convention. A highlight can identify where to begin.
2. **Explain the missing step.** Project out one normalized band state. In a
   two-band model its orthogonal complement has complex dimension one, so
   the two projected derivatives have the form $D_xu=a v$ and $D_yu=b v$.
   Here $v$ spans the complement and $a,b$ are complex, possibly zero.
   Their Gram matrix has rank at most one. A null direction therefore
   exists at each momentum and can change across the band. The ideal
   condition asks for a common direction. When using Eq. (74), keep the
   orientation fixed and check the curvature sign. Record this rank
   argument as a reconstruction alongside the source passage.
3. **Keep each part where the next reader needs it.** The paper map records
   the version and inspected sections. Put the calculation in its section
   note. Reuse the existing explanation of the quantum geometric tensor.
   If a new shared reading is warranted, add its index entry in the same edit.
   Preserve the researcher's questions and corrections. Mark only the coverage
   actually read. A generated page or a highlight cannot establish mastery.
4. **Connect two uses.** A band-design topic needs to test a common direction.
   A numerical topic needs to know why a small determinant residual alone is
   an inadequate diagnostic. Both link to the same calculation. Keep each
   topic's inference, limits and continuation in its own main note.

For example, a topic at `bands/research.md` might say

```md
The [rank argument](../knowledge/papers/2606.05496/07.1-bounds.md)
explains why we still have to test a common direction across momenta.
```

The sentence gives the edge its meaning. Reuse the project's actual filenames.
Add the prerequisite link where the derivation uses it. If nothing durable
changed, just point the reader to the existing passage.

## If Zotero holds the source

Match the library and parent record by DOI or arXiv ID and authors. Check the
specific attachment against the edition inspected. Two revisions can share
a parent and disagree on page numbers. For a personal library, the following
patterns illustrate three separate identifiers. Substitute verified values
only in a local reading that benefits from them.

| What to open | Example pattern |
| --- | --- |
| Parent in ZotLit | `obsidian://zotlit/show-in-library?item-key=PARENT_KEY` |
| Parent in Zotero Desktop | `zotero://select/library/items/PARENT_KEY` |
| PDF in Zotero Desktop at a physical page | `zotero://open-pdf/library/items/PDF_KEY?page=25` |
| Note in Obsidian | `obsidian://open?vault=VAULT_NAME&file=NOTE_PATH` |
| Manuscript citation | `\cite{EXPORTED_CITEKEY}` from the manuscript bibliography |

For group libraries use the actual group-specific links. If the researcher
uses [ZotLit](https://zotlit.com/docs/how-to/migrate-from-zotero-integration),
its `zotero-key` property can associate an existing map with the parent.
For an internal page link, see the [ZotLit reader settings](../../aitp-initial/references/obsidian-codex.md#connect-a-zotero-pdf).
A local file URL can break if the attachment is renamed or its storage moves.
Resolve it again from the attachment key. Keep personal identifiers and
workstation paths out of public examples.
Keep a readable version, section and equation beside any app shortcut.
If only a different edition is available, flag the mismatch and verify the
locator before reusing it.

Read stored PDFs in place when available. Respect existing offline source
copies. Keep imported annotation text separate from authored reasoning and
review marks. Reopening a paper should find its existing map. Check for
duplicates and preserve human text before refreshing a generated region.
[Library writes](../../aitp-research/references/literature.md#use-zotero-as-the-persistent-literature-library)
and sync changes have their own scope, and background filing stays silent
(no app launches or `zotero://` navigation), as do read-only lookups. An
explicit researcher request to open the active paper or note during guided
co-reading authorizes foreground opening of the verified attachment page
(`zotero://open-pdf/...?page=N`) or note (`obsidian://open?...`) without
re-confirming each step; verify the edition and target path first, and report
separately what was resolved on disk and what was opened.

## If Obsidian displays the workspace

Use relative Markdown links. For a small, coherent tree a common vault root
can cover topics and shared knowledge. Check whether hidden directories,
separate vaults or generated files limit what the reader can see. An
[Obsidian URI](https://obsidian.md/help/uri) can open a second vault.
Its native graph has a separate index.

For a large working tree, start at the root `research.md`, folder map and
shared index. Follow links into topics, branches, readings and concepts.
Give repeated names such as `research.md` a title and parent path. Show
incoming uses and outgoing dependencies with the original link text. Keep
build trees, environments, frozen copies and raw runs out of the overview.
Leave a route to the cited evidence. A local graph or a filtered
[Base](https://obsidian.md/help/bases) can be regenerated from the notes.
Keep status and review decisions in the owning files.

**Check a round trip.** Follow a question to its reading, inspect the
specified source passage, then find both applications. Try the Markdown
route without the apps. If an app is available, check the destination and
page there too. Report separately what was resolved on disk and what was
opened. After a move, recheck app shortcuts as well as relative links.

## Move an existing knowledge vault

Move files only when requested. Check whether the source is a directory,
a link or a mounted folder. Locate the live vault by its registration and
index. A historical parent name alone says little about where the files live.

1. Close the vault before moving it. Preserve the original registration,
   layout and hidden settings. Record file hashes and resolved links in
   both directions, including headings. Check for pending edits and a
   conflicting destination. Keep a local recovery copy of files to edit.
2. Move the vault once. Keep its identity and settings, update its registered
   path and rebase each link from its new source to its intended destination.
   For example, moving `shared/knowledge/` to `knowledge/` changes a topic's
   `../shared/knowledge/index.md` to `../knowledge/index.md`. A link from
   that index to `../../bands/research.md` becomes `../bands/research.md`.
   Links within the vault usually stay unchanged. Preserve historical snapshots.
3. Check setup instructions, app shortcuts and helpers that compute the
   workspace root from directory depth. Keep command-line link checks usable
   without an optional UI plugin. Compare the resolved targets and headings
   before and after the move, then verify unchanged files by hash. Distinguish
   an on-disk check from opening a note and its PDF in the running app.
