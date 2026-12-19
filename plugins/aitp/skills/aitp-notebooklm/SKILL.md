---
name: aitp-notebooklm
description: Prepare or use a NotebookLM (Gemini Notebook) study session from selected papers, lectures or notes. Use for notebook sources, grounded comparisons, Studio Audio Overviews in a signed-in browser and offline preparation.
---

# Study one question with selected sources

Start with the requested outcome. A request for a prompt or source list
can be completed locally. For a derivation, a reading pause or a disputed
answer, go straight to [human learning](../aitp-human-learning/SKILL.md).
Mentioning where a confusing answer came from does not require opening a notebook.

## Choose the material

Reuse the question, notation and last actual reading position already recovered.
For review, separate what the reader covered from later AI summaries. Label
prerequisites and previews. For a new subject, the supplied question suffices.

Choose the smallest useful set within scope. Identify each source by title,
version and the passage or timestamp that serves the question. Mark
uninspected candidates. If the next step starts on the same page, locate
the last paragraph or equation in scope. Distinguish the author's claim
from a worked example added by the tutor. For a source-only request,
leave additions outside the source and the generation prompt.
Use [existing readings and library records](../aitp-memory/references/zotero-obsidian.md)
when available. Keep Zotero keys and local paths on the local side. Prefer
the original over a generated summary of it. Keep the source list separate
from instructions so a prompt never becomes evidence.

## Prepare the requested activity

Give the learner a usable local result even without a connection. For a
NotebookLM handoff, separate the sources to select from a paste-ready prompt
in the requested language. Honor the requested scope, format and duration.
Use just the relevant pattern. For review, state a concrete stopping point
in the prompt so the output does not give away the next step.

- **Compare sources.** Ask for each author's definition, assumptions and
  decisive passage before translating notation. Ask what remains unsupported.
  Select only the intended sources. With no source selector, state the limit.
- **Audio review.** Open with a physical puzzle, follow one example through
  the difficult step and end at the open question. Say what each symbol means
  aloud. For local listening, use an available offline voice in the requested
  language and label it as local synthesis. If unavailable, supply the script.
  A request for a prompt alone needs neither audio nor a script.
- **Map.** Connect prerequisites to the result. Label each arrow with the
  operation or assumption it needs. Mark conjectural links.
- **Practice.** Change one assumption in a worked example. Keep the solution
  and its source separate so the learner can try first if desired.

For example, a prompt for comparing two papers might read

> Use only the two selected papers. Where does each introduce periodic
> boundaries? Cite the passage and identify the first step that needs them.
> If a paper is silent, say so. End with one question about open boundaries.

## Use the notebook when requested

Check the actual connector's tools and access before promising an action.
The [official MCP tool list](https://developers.google.com/notebook/docs/mcp)
and [Notebook interface](https://support.google.com/gemininotebook/answer/16206563)
can differ. An import tool alone cannot demonstrate that chat or Studio ran.
Use an available authorized interface for the requested operation. No account,
extra package or change to workspace mode is required for local preparation.

Match the destination by link or ID. Check for an existing source by edition
and identifier before adding it. If the destination is ambiguous, prepare
locally while resolving it. Keep uploads and prompts within the agreed
material and destination. Access to a library or vault grants no permission
to send it. Exclude private notes, annotations, unpublished work and personal
learning history unless specifically included. If only a passage is in scope,
do not send the whole file. A prompt limiting the discussion cannot limit
what a file upload discloses.

Check import status and selected sources before generation. After a timeout,
inspect the notebook or job before retrying. Distinguish a prepared prompt,
a pending import and a finished artifact. Return the verified link or file
when available and name any missing sources or remaining manual action.

## Generate an Audio Overview in Studio

For a requested NotebookLM recording, use an authorized signed-in browser
when the connector cannot generate it. Look for an existing notebook link
in the topic guide. Keep account details and notebook IDs out of shared Skill
files. If Google needs a sign-in, let the user handle it in the browser.
Label any local alternative clearly and keep it separate from Google output.

1. In Sources, remember the exact selection before changing it. Match by
   title and version, since list numbers can change. Select only the intended
   material, checking for grouped chats as well as papers. If the notebook
   already contains a whole paper, a paragraph prompt limits the intended
   discussion but cannot guarantee that only that paragraph is used.
2. In Studio, open Audio Overview customization. For a two-host discussion
   choose Deep Dive, then set the requested language and an available length.
   Check the source count and prompt before generating once. After acceptance
   or cancellation, restore the prior selection if you changed it. On an
   ambiguous submission, check Studio first. Preserve any concurrent user edits.
3. Wait for a playable item, then check its prompt and source list when
   available. If a download event times out, check for the matching new,
   completed file before trying again. Verify format and duration. Return
   the file or the existing notebook link with the recording title. Keep
   sharing settings unchanged.

Before recommending a generated recap, check what you can actually inspect.
For audio, distinguish file and duration checks from listening or checking a
transcript. Check the ending against the open question. If an overview
continues past it, flag the overrun and offer a bounded local alternative.

## Return to the text

Check consequential claims against the original passage, including signs,
assumptions and notation. Use [external AI review](../aitp-human-learning/references/external-ai.md)
for discrepancies. Where a citation cannot be checked, keep the claim open.
Return to the reader's question and exact stopping point. A generated review
changes neither reading progress nor the research agenda.

Keep useful corrections, open questions and checked derivations in their
[existing homes](../aitp-memory/SKILL.md#where-discussion-outcomes-land).
Link a reusable artifact once if helpful. Skip routine copies of chats,
summaries, maps and quizzes in Obsidian unless the researcher wants them.
