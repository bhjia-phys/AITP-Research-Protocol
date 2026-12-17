# Read a paper and ask Codex in Obsidian

Use this optional desktop setup for two independent tasks. **Claudian** puts
Codex and AITP beside a note. **ZotLit** opens an existing Zotero PDF inside
Obsidian. Install either part on its own or combine them. Plain Markdown
still works without either app. Skip desktop setup on a remote host.

For an existing workspace, keep its reading and filing agreement. For a new
one, [choose what to save](../SKILL.md) separately. Give the steps as
instructions unless the researcher requested installation or configuration.
Enable only the requested components in the intended vault.

**Tested example.** Windows desktop, Obsidian 1.15.1, Zotero 10.0.11,
ZotLit 2.2.4, Claudian 2.3.61 and Codex CLI 0.167.0 with ChatGPT sign-in.
The examples below use these menu labels. Other versions can differ.
The [ZotLit compatibility table](https://zotlit.com/docs/answers/zotero-and-obsidian-versions)
lists requirements for the app and its installer separately.

## Choose the vault and the material

Open the existing knowledge folder as an Obsidian vault. If starting fresh,
one vault containing the topic notes and the shared index is sufficient.
Keep an existing split between a project and a knowledge vault. A link that
opens a second vault does not give the agent access to it. Keep ordinary
relative links alongside app shortcuts where useful.

In a large research workspace, a top-level `knowledge/` beside the topic
folders can keep generated files outside the vault. Use the native File
explorer and Search first. On supported desktops, [open a file outside the
vault](https://obsidian.md/help/manage-notes) in place. Showing all file
types makes scripts visible but does not supply a code editor. For ordinary
web links, **Core plugins → Web viewer** can open pages in tabs. Prefer
the regular browser for sign-ins and the Zotero Connector. See
[Web viewer](https://obsidian.md/help/plugins/web-viewer). For a requested
[move](../../aitp-memory/references/zotero-obsidian.md#move-an-existing-knowledge-vault),
check the existing paths and links first.

In **Settings → Community plugins**, review the publisher and install and
enable the chosen plugins in this vault. In Chinese the section is **第三方插件**.
Claudian can launch local tools and read or change files. Model requests
can send context to the provider. Begin with a public example, check linked
content and tool permissions, and leave approval safeguards in place.
Do not copy another person's vault settings, tokens, chat history or
machine paths. No custom graph plugin or Obsidian CLI is required.

## Connect Codex and AITP

1. In a terminal under the account running Obsidian, check the
   [Codex CLI](https://developers.openai.com/codex/cli/). On Windows use
   PowerShell. If missing, install the CLI using the official guide. For
   an npm installation with Node.js available, run `npm install -g @openai/codex`.

   ```powershell
   codex --version
   codex login status
   codex plugin list
   ```

   If signed out, run `codex login` and complete sign-in yourself. An
   existing ChatGPT login in the CLI worked without pasting an API key into
   Obsidian. Look for `aitp@aitp-protocol` with status installed and enabled.

2. Skip installation if AITP is already enabled. For a fresh installation
   from the public repository, use the following commands. Skip the first
   command if the marketplace is already registered.

   ```powershell
   codex plugin marketplace add bhjia-phys/AITP-Research-Protocol --ref main
   codex plugin add aitp@aitp-protocol
   codex plugin list
   ```

   For a local development checkout, replace the marketplace command with
   `codex plugin marketplace add .` from the repository root. Omit `--ref`
   for a local path. Check the installed version before relying on a change
   made only in a checkout.

3. In Obsidian enable [Claudian by Yishen Tu](https://community.obsidian.md/plugins/realclaudian)
   (plugin ID `realclaudian`). Go to **Settings → Claudian → Providers**,
   select the **Codex** icon and enable **Codex CLI**. On Windows select
   **Native Windows** for the installation above. Leave the optional CLI
   path blank if auto-detection shows the expected version. If detection
   fails, restart Obsidian after installing the CLI. Use `where.exe codex`
   to locate the launcher. A detected `codex.cmd` worked on Windows.
   Use the actual path on this machine if an override is necessary.

4. **Select a model.** Still on the Codex provider page, scroll to
   **Models → Browse models**. Click **Discover** or **Refresh**, wait
   for the list, then **check the box** for an available chat model.
   Confirm **Selected** contains it and **Visible** is at least one.
   GPT-6.3 Astra with High effort was used in the example. Choose among
   the models and effort levels offered to this account.

5. Open Claudian from the ribbon. Start a **New conversation** and verify
   the Codex icon and model at the bottom of the composer. If an old tab
   still shows Claude, select the Codex model in a new conversation.
   This opens a separate conversation. Supply the relevant note or question
   to resume work from another chat.

## Check a real answer

Remove the current note from the composer for this test. Verify **Linked
content** shows **None**. Type `$aitp` and wait for the skill list. Select
`$aitp:aitp-human-learning` from the menu and send this public example.

> Use one sentence and a formula. Why does multiplying a normalized state
> by a global phase leave the overlap magnitude equal to one? Do not search
> the web, run commands or read or change vault files.

Check that a reply arrives in the sidebar and the equation renders. The
answer should use $|\langle\psi|e^{i\theta}\psi\rangle|=1$.
The menu checks skill discovery. A response checks model access. Neither
alone establishes that every skill or tool works. Look up
`$aitp:aitp-literature` for a source search and `$aitp:aitp-memory` to
recover an existing question. The list varies with the AITP version.

## Connect a Zotero PDF

1. In Zotero Desktop, find an existing **parent item** with an attached
   PDF that opens locally. Check the version on its first page. A URL-only
   record cannot pass this test.
2. Enable [ZotLit](https://community.obsidian.md/plugins/zotlit) in the
   same vault. Check **Settings → ZotLit → Zotero → Zotero database**.
   If the wrong library appears, check **Zotero location** and the profile.
   For a custom **Data directory override** choose the folder containing
   `zotero.sqlite`. Leave read mode on Auto initially. See
   [ZotLit settings](https://zotlit.com/docs/reference/settings).
   The Companion add-on and annotation write access are optional for reading.
3. Match by DOI or arXiv ID and authors. Reuse the existing paper note.
   If creating a note is in scope, link it from the index and the question
   that uses it. For a personal library, replace the placeholders in this
   example with the actual keys and a checked page. Merge properties into
   any existing frontmatter. Keep the researcher's own text intact.

   ```markdown
   ---
   kind: paper
   zotero-key: "PARENT_KEY"
   arxiv: "PAPER_IDv1"
   reading_depth: located
   ---

   [Item in ZotLit](obsidian://zotlit/show-in-library?item-key=PARENT_KEY)
   PDF p. 4, Eq. (1)

   ## My questions
   ```

   The property and the [ZotLit library link](https://zotlit.com/docs/reference/protocol-links)
   use the **parent** key. Find the parent in ZotLit's Library View or use
   verified Zotero item metadata. Omit the arXiv field when inapplicable.
   Group libraries need group-specific links. A BibTeX key serves a separate
   purpose. See the [worked reading example](../../aitp-memory/references/zotero-obsidian.md).

4. Open the note, press **Ctrl+P** on Windows and run **ZotLit: Open PDF**
   (**ZotLit: 打开 PDF**). Enter a known PDF page in the toolbar and check
   the equation or figure. Return to the note with the back arrow.
   For a direct page link, enable **ZotLit → Reader → Open PDF file links
   in Obsidian**. Use the verified attachment's encoded file URL with
   `#page=4`. Keep the page number and edition readable on other machines.
   A `zotero://open-pdf` link with just a page number can launch Zotero.
   For highlights use the [annotation link](https://zotlit.com/docs/how-to/open-pdf-in-obsidian)
   ZotLit generated. Keep the annotation identifier intact.

### Add a new paper

[ZotLit](https://zotlit.com/docs/setup/what-zotlit-reads-and-writes)
reads an existing library. Its note import brings material into Obsidian.
To add a paper to Zotero, use the [Zotero Connector](https://www.zotero.org/support/connector)
on the publisher or preprint page in the regular browser, or follow the
[authorized filing workflow](../../aitp-research/references/literature.md#use-zotero-as-the-persistent-literature-library)
for a local PDF. Verify the saved attachment before refreshing ZotLit.
When setting a literature note folder, use the established paper directory
and match existing notes by parent key before generating one.

### Optional key lookup in a personal library

If you cannot see the keys in the library view, Zotero Desktop's
[local API](https://www.zotero.org/support/dev/web_api/v3/local_api)
can show them. Use this route only if you want to allow other local
applications to read the library. The switch is in **Zotero → Settings →
Advanced → Allow other applications on this computer to communicate with
Zotero**. Keep the port local. Leave the switch alone if using ZotLit alone.

With Zotero running, substitute a distinctive title fragment in PowerShell.
Check the title and DOI before using the returned parent key in the second
query. Both requests only read metadata.

```powershell
$library = 'http://localhost:23119/api/users/0'
$query = [uri]::EscapeDataString('distinctive title fragment')
$items = Invoke-RestMethod "$library/items/top?q=$query"
$items | ForEach-Object { $_.data } | Select-Object key, title, DOI

$parent = 'PARENT_KEY'
$children = Invoke-RestMethod "$library/items/$parent/children"
$children | ForEach-Object { $_.data } |
    Where-Object { $_.contentType -eq 'application/pdf' } |
    Select-Object key, filename, parentItem
```

Use the selected PDF's attachment key to retrieve its local file URL
from `GET /api/users/0/items/PDF_KEY/file/view/url` on Zotero 10.
If there are several versions or supplements, check the first page of
the stored file and the intended passage before linking it.

## Read and ask

Start a new conversation beside the paper. Check the linked note or
selection before sending. Test Markdown selection and PDF selection
separately with a short public sentence. Ask for its first few words
without a file lookup. Check the returned words against the screen.
If the selection or page is missing, provide a permitted excerpt, paper ID,
version, PDF page and equation number explicitly. Check mathematical symbols
against the rendered page. A PDF opening in ZotLit does not establish that
the sidebar received the page.

For a first reading, select the learning skill and try this request.

> 请从我给出的这一段开始，先解释作者要解决的问题，再讲一个推理步骤。
> 区分原文和补充推导，先不要改笔记。

After discussion, follow the existing agreement about linked notes and
library filing. Keep human annotations and AI reconstructions distinct.
Verify a return path from the topic to the reading and back.

### Check retrieval in a fresh conversation

Use a public paper note and an index that links to it in the same vault.
Open the index in Obsidian, follow the link and check **Backlinks** on the
paper note. Then start a new Codex conversation. Remove the linked note,
select `$aitp:aitp-memory` and substitute the actual index path and paper
identifier below. Use this test only when those notes may be read by Codex.

> 请只读 `INDEX.md` 和它直接链接的文献笔记，查找 `PAPER_ID`。
> 给出笔记相对路径和其中记录的一个问题。找不到就说明缺什么，不要联网或写文件。

Open the returned path yourself and compare the question with the note.
If the index is outside the vault, test navigation and agent access
separately. A correct answer from the current chat could come from earlier
messages, which is why this check starts in a new one.

## Diagnose a missing connection

| Observation | Next check |
| --- | --- |
| Green CLI indicator but **Model unavailable** | Open the Codex provider's Models section. If **Discovered** is zero, click **Discover**. If **Visible** is zero after discovery, check a model in the list. Confirm the new chat shows it. |
| Discovery stays empty or errors | Check `codex login status`, the detected executable, Windows versus WSL and account availability. Do not change system-wide network settings to diagnose a model picker. |
| Codex answers but `$aitp` is empty | Check `codex plugin list` under the same user, CLI environment and Codex home. Confirm the plugin is enabled, reopen Obsidian and start a new Codex chat. |
| PDF opens in Zotero only | Check the note's parent key, ZotLit library scope and local attachment. Use the ZotLit command for the internal viewer. |
| The agent cannot find a second vault | Supply the relevant permitted context explicitly. Check the workspace root before broadening access. |

When reporting a setup, give the versions, the selected provider and model,
which checks passed, and any untested steps. This Windows example verified
the skill menu, a public learning question and an internal PDF page.
Direct Markdown or PDF selection, automatic page capture, cross-vault agent access,
annotation writes and the Antigravity backend need separate checks.
