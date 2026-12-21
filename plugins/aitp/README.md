# AITP

AITP supports research memory in living main notes, research and writing
guidance, and direct Skill distillation. The bundle contains instructions, optional
manuscript assets and two read-only subagent prompts (a reviewer and an independent reader),
with no runtime of its own; optional topic helpers and reply hooks use standard-library Python. This development
tree adds the research backbone (a root note, topic trees, reachability, seeds and a
visible close), a single entry with a research cycle, verification, computational and
benchmark procedures, synthesis across sources, reviewed plans, hand-offs and parallel
work, main and supporting note standards, source-based learning and domain methods,
beyond the historical 1.1.0 release. Real research examples are pending review.

Two optional cross-model collaboration Skills mirror each other by host:
[aitp-gemini-collaboration](skills/aitp-gemini-collaboration/SKILL.md) uses Computer Use
in Codex to consult Gemini about a research step or re-explain
a difficult passage.
[aitp-codex-collaboration](skills/aitp-codex-collaboration/SKILL.md) lets Google
Antigravity delegate independent formula checks, adversarial
reviews and bounded coding or numerical work to the local OpenAI Codex CLI
(`codex exec`) in the background while keeping AITP note ownership in the lead
session.

## Where to start

Choose the [workspace mode](skills/aitp-memory/references/workspace-modes.md)
from the request and project agreement. Start locally by default. Hybrid
shares selected work. Cloud uses a remote copy with temporary execution space.
The [directory example](skills/aitp-memory/references/workspace-modes.md#find-a-file)
works in all three modes. Keep the files and their links in place.

| Need | Skill or directory |
| --- | --- |
| First use | [aitp-initial](skills/aitp-initial/SKILL.md) establishes missing workspace preferences once. Later work uses the saved choices. See the optional [Obsidian setup](skills/aitp-initial/references/obsidian-codex.md) for ZotLit and Codex via Claudian. |
| Core research | [Memory](skills/aitp-memory/SKILL.md), [research](skills/aitp-research/SKILL.md), [verification](skills/aitp-verify/SKILL.md), [writing](skills/aitp-writing/SKILL.md) and [distillation](skills/aitp-distill/SKILL.md) |
| Human interaction | [Brainstorming](skills/aitp-human-brainstorming/SKILL.md) and [learning](skills/aitp-human-learning/SKILL.md) |
| Optional study materials | [NotebookLM](skills/aitp-notebooklm/SKILL.md) prepares selected sources, comparisons and review prompts. For audio, use [Studio in an authorized browser session](skills/aitp-notebooklm/SKILL.md#generate-an-audio-overview-in-studio) when available. [aitp-translate](skills/aitp-translate/SKILL.md) handles explicitly requested faithful translations (slices or full 1:1 Markdown/lecture-note PDFs) with locked terminology and two-pass review. |
| AITP maintenance | [Improving AITP during use](skills/aitp-improve/SKILL.md) with a separate session where authorized |
| Papers and connected notes | [An optional Zotero and Obsidian workflow](skills/aitp-memory/references/zotero-obsidian.md) for a paper, its derivation and its uses across topics |
| Collaboration | The optional host adapters above. Keep one owner for each edit. |
| Storage | [Backups, selective recovery and shared checkpoints](skills/aitp-cloud-storage/SKILL.md) when needed |
| Domain methods | [Method library](skills/aitp-research/references/method-library.md) under `skills/aitp-research/methods/` |

## Installation

Codex and Google Antigravity are the two maintained platforms. Other host
adapters are frozen. Their version numbers can differ from this release.

For **Codex**, install AITP from the repository marketplace on `main`. The source checkout records the Codex version in `plugins/aitp/.codex-plugin/plugin.json`.

```sh
codex plugin marketplace add bhjia-phys/AITP-Research-Protocol --ref main
codex plugin add aitp@aitp-protocol
```

For **Google Antigravity**, install from the repository root:

```sh
python3 scripts/install-antigravity.py   # macOS / Linux
python scripts/install-antigravity.py    # Windows
```

Antigravity uses the native root [`plugin.json`](plugin.json) and [`hooks.json`](hooks.json)
(bridged via [`hooks/antigravity_hook.py`](hooks/antigravity_hook.py)) alongside the same
`skills/` and `assets/` tree. The installer copies the bundle to
`~/.gemini/config/plugins/aitp/`, adapts the installed copies of `agents/aitp-reader.md` and
`agents/aitp-reviewer.md` to Antigravity's subagent schema, and configures the host Python
command in `hooks.json`. The repository guide is in `docs/antigravity.md`.

Start a new host thread after installation.


## The architecture: a backbone and the processes that grow it

`research.md` is the researcher's long-term memory and the backbone of the research. Each
one is a living account of the question at its own level: a root note for the
whole research workspace (directions, cross-topic connections, seeds of new ideas, agreed
agenda and standing agreements), topic notes, and branch notes inside topics. Every
retained paper, derivation, experiment and output has one home and a link path from the
root and from the note that uses it.

Question ownership, stage progress, evidence locations and reusable understanding are
different parts of this structure. Each substantial question owns its main note and
[open or archived stage bundles](skills/aitp-memory/references/plans.md); the
[material map](skills/aitp-memory/references/local-assets.md) keeps supporting notes,
literature, code, runs, data, figures and manuscripts at their actual homes. Shared
[knowledge](skills/aitp-memory/references/shared-knowledge.md) explains foundations and
source methods used by several questions. These locations are created as needed, not
as a mandatory tree. The [placement table](skills/aitp-memory/references/asset-placement.md)
and [machine-readable rule](assets/placement-rules.json) admit and scan `plan/` and
`archive/`; closed stages retain qualified outcomes, not automatic proof status.

[Stage outcomes](skills/aitp-memory/references/research-history.md) connect a finding
to its selected deliverable, supporting knowledge and implementation. When a route
changes, keep the evidence, decision and surviving results at the affected question.

The Skills work around that backbone. Each says what it reads, what it writes
back and where, and what it can trigger next. They reuse one recovered context rather
than restarting the cycle at each cross-reference. The root and branch details are
loaded only when needed through memory's references.

The lead handles routine local checks directly. One decisive research claim ordinarily
needs the lead and an independent reviewer. Add workers when distinct evidence or
coordination warrants it. The [research team procedure](skills/aitp-research/references/research-teams.md)
covers model capability, live review and how the lead changes course.

- [aitp-memory](skills/aitp-memory/SKILL.md) is the single entry for research work and
  substantive physics discussions. It opens with the
  [research cycle](skills/aitp-memory/SKILL.md#the-research-cycle). In summary:
  recover the request and agreement; read what the operation needs, and the whole affected
  account before a reinterpretation or restructuring; explain
  what the task should settle; do the work and check consequential claims; retain outcomes
  in their homes and repair affected uses; close with the supported answer and the
  warranted next move. It also keeps the root, topic trees, seeds and plans, answers
  status questions and resumes on "continue". To test whether a newcomer can
  recover the work from notes alone, use the [recovery test](skills/aitp-memory/references/status-and-continuation.md#test-recovery-from-notes-alone).
  Use [route review](skills/aitp-memory/references/research-history.md#review-the-route)
  for advice on a proposed direction and [inference checks](skills/aitp-verify/SKILL.md#check-the-inference)
  for whether the result supports a claim.
- [aitp-research](skills/aitp-research/SKILL.md) guides investigation: derivations,
  synthesis across sources, discriminating calculations, implementation, debugging,
  benchmark suites and literature, with domain methods for GW/LibRPA, quantum chaos
  and [open quantum systems](skills/aitp-research/methods/open-quantum-systems/README.md).
  The focused [aitp-literature](skills/aitp-research/methods/literature/aitp-literature/SKILL.md)
  Skill finds and checks primary sources for a defined physics question.
  Before detailed discussion it verifies agreed filing, updates linked
  readings where requested and identifies gaps in either step.
- [aitp-verify](skills/aitp-verify/SKILL.md) checks a consequential claim, number,
  reference or document before it is relied on, and assesses another model's review.
- [aitp-writing](skills/aitp-writing/SKILL.md) develops research notes and, when requested,
  LaTeX manuscripts and PDFs for formal theory, numerical studies and mixed work.
  It connects the argument in prose, checks the structure of completed drafts, and
  preserves scientific meaning during language edits; teaching notes also test whether
  the reader can reconstruct the needed operations.
- [aitp-human-learning](skills/aitp-human-learning/SKILL.md) adapts explanations to the
  learner's question and difficulty, without compulsory quizzes.
- [aitp-human-brainstorming](skills/aitp-human-brainstorming/SKILL.md) resolves the
  researcher's consequential choices and turns ideas into seeds or agreed branches.
- [aitp-distill](skills/aitp-distill/SKILL.md) turns a demonstrated procedure into a
  focused local Skill.
- [aitp-improve](skills/aitp-improve/SKILL.md) hands off a concrete problem
  with AITP itself while the researcher continues working.
- [aitp-cloud-storage](skills/aitp-cloud-storage/SKILL.md) checks storage
  declarations, backs up exact runs and restores verified files across machines.
  [When to use Google Drive](skills/aitp-cloud-storage/SKILL.md#when-to-use-google-drive)
  distinguishes live status checks, selective reads and authorized backups.
  [Preview a handoff](skills/aitp-cloud-storage/SKILL.md#preview-a-handoff)
  before combining local and remote edits. The
  [bundled helper](skills/aitp-cloud-storage/scripts/cloud.py) works without
  workspace-specific scripts. Remote transfers use the host's authorized tools.

```mermaid
flowchart TB
  M["aitp-memory: entry and research cycle"] --> B["Backbone: root, topics and branches"]
  B <--> L["Learn and discuss<br/>human-learning, human-brainstorming"]
  B <--> R["Investigate and compute<br/>aitp-research and domain methods"]
  L --> V["aitp-verify"]
  R <--> V
  V --> B
  R <--> E["Evidence: sources, derivations, plans, code, runs, benchmarks, figures"]
  B <--> K["Shared knowledge: index, explanations, source readings"]
  B --> W["aitp-writing: notes, figures, JHEP PDFs"]
  B --> D["aitp-distill: reusable methods"]
  M -.->|Observed problem and dispatch agreement| I["aitp-improve → independent maintenance session"]
```

Routine work and ordinary organization proceed without repeated permission: placing
files, creating supporting notes and run folders, recording seeds, building the home of an
agreed branch. A new line of investigation, a material change of objective, an expensive
campaign, an installation, a cluster submission or a publication is proposed first, unless
the current request or an existing applicable agreement already covers it; a standing
agreement recorded in the root is one such agreement. A task may pass through
several Skills, and a directly opened Skill applies the same cycle.
Consequential algorithm choices, including numerical-method changes at fixed physical
equations, are surfaced before dependent edits or runs. Give concrete alternatives,
a recommendation and the relevant accuracy/cost tradeoffs; wait for the researcher's
choice unless already settled or explicitly delegated. This is AITP's default and
needs no personal agreement entry. Implementation and bug fixes within the chosen
method continue without repeated questions.

Keep general procedures in the Skills. Workspace instructions hold local context,
personal preferences and genuine overrides; root standing agreements hold concrete
workspace-wide delegations or exceptions. Refer to the protocol instead of copying
its general rules into those files.

To request automatic maintenance for a workspace, the researcher can say

> When AITP causes avoidable work that could recur here, automatically open
> an independent session in my AITP source project. Send a sanitized example.
> Allow small local fixes and tests. Keep installations and releases separate.

The agent uses the host's session tools when that request applies. A host
may require a direct request in the current conversation. If it cannot
start the session, the example stays in the reply. No background service
monitors research conversations.

The first note and substantive revisions use [main-note
writing](skills/aitp-writing/references/research-note.md): a concise, connected argument
with decisive conditions, useful failures and uncertainty, linked to full derivations
and assets. New notes start from the [living-note
starter](skills/aitp-writing/assets/research-topic.md): an opening of about one screen
with the question, scope, current answer and decisive gap; Current work, where each live
thread's continuation has one owner and a dated entry, and a parent points to a branch's
thread without copying its next step; the scientific account; and optional decisions and
retained alternatives. Outlines for a [compact
argument](skills/aitp-writing/assets/research-letter.md), [theory or
learning](skills/aitp-writing/assets/research-theory.md) and [computational and mixed
work](skills/aitp-writing/assets/research-computational.md) suggest the account's order
and serve requested papers; their [journal
sources](skills/aitp-writing/references/journal-templates.md) explain what was adapted
from PRL, PRX, JHEP and PRB. Headings stay flexible; the main note's soft size budget
signals repetition, never a requirement to remove decisive reasoning. Memory
and writing edit the same account. It should let a returning agent choose the next
useful inference: why the main line matters, what each branch contributes and which
completed route need not be repeated. A folder map alone does not express these
scientific relationships. After changing an argument, follow its evidence route into the
owning explanation and actual source or numerical assets. Check known users of a changed
branch conclusion, including another parent or sibling; valid links alone do not
establish that their meanings agree.

During use, they also [repair an older main note](skills/aitp-memory/SKILL.md#repair-an-outdated-main-note-during-use)
when its current organization obscures the supported answer, conditions, evidence
or continuation. Within the current editing scope, this needs no separate
maintenance request or new scientific result. Preserve useful reasoning and
history; different headings alone require no rewrite. A usable note, unchanged
revisit or explicit read-only request does not trigger a maintenance write.
This is upkeep during research, not a background or installation-time migration.

[Side investigations](skills/aitp-writing/references/supporting-notes.md#follow-a-side-investigation)
keep their motivation, agreed objective and approach, and connection to the
originating question, even before results exist. Research guides discussion and
agreement before independent branches or material changes of stage objective or
route; work within an existing agreement continues without repeated confirmation.
Memory retains the agreement in the branch's `research.md`. An agreed independent
research branch gets its own folder and main note unless a suitable home already
exists; short diagnostics stay with the existing question. The nearest README maps
the folders, while the originating and branch main notes link each other and
explain their scientific relationship. As branches develop, memory's
[topic-tree checks](skills/aitp-memory/SKILL.md#keep-the-topic-tree-clear) keep
each branch's evidence in the branch and its implication in the parent, and carry
a changed branch answer into the parent at handoff. Writing connects plans, derivations,
implementation and results there, splitting detail only when useful. Reuse
existing notes and asset locations through links. Authorized organization can
establish clear branch homes without another approval; unresolved choices that
would change scientific scope use human brainstorming first.

Use [supporting-note writing](skills/aitp-writing/references/supporting-notes.md)
for detailed explanations and [citation conventions](skills/aitp-writing/references/citations.md)
for equations and evidence links. Reusable understanding can live in an optional
[shared collection outside topics](skills/aitp-memory/references/shared-knowledge.md).
It holds:
- atoms covering individual concepts, techniques, theorems, examples or results
- source readings with a paper map and section notes
- learning notes organized by question
- optional author collections

One index lists these by area. Read the index once at the start of a theoretical
derivation, a conceptual question, or a reading or study task, including theory within
numerical work. Check it before creating an atom. Reuse needs no write.

At a natural pause, retain a new explanation, technique (theoretical or numerical) or
correction that another question could use. Decide this in the same pass as the topic
note, even if the work needed no lookup. It enters as an index row
that cites the research note and names the question rather than restating the result,
marked provisional. A shared atom is written from it only after
the researcher confirms the result. Review rows when their cited note changes; update
only affected locations, scope, support, review state or qualifications.
Link prerequisites, related ideas and applications in ordinary
prose, following only what the current argument needs.

For learning interaction, use
[aitp-human-learning](skills/aitp-human-learning/SKILL.md); for exposition, use
[learning from sources](skills/aitp-writing/references/learning.md).
The main note explains the developing whole-topic argument; a supporting note
lets its reader follow and use a specific result from stated prerequisites.
Choose whether a passage should support understanding, reproduction or proof.
Expand a primary lecture around concrete difficulties and use reader feedback
to improve the next explanation. A teaching PDF retains that purpose and depth
when using journal typography. Neither an authored explanation nor silence
establishes learner understanding. No learning ledger is required.

[Corrections follow affected claims](skills/aitp-writing/references/supporting-notes.md#correct-claims-and-keep-earlier-routes-findable)
across main and supporting notes. Useful material omitted from the main account
can remain linked from an existing README or index. Known errors or unresolved
objections stay visible where the old material is read, with corrected treatment
linked when available. No automatic synchronization or deletion is implied.

## Independent review

[`agents/aitp-reviewer.md`](agents/aitp-reviewer.md) is a read-only reviewer that checks
whether the research record is faithful to the work: **complete** (every consequential
result, decision, question and change of state recoverable, with its content), **sound**
(no claim beyond its evidence), **preserved** (nothing valid lost, including other sessions'
edits) and **coherent** (one owner per fact, every use consistent, no appended chronology).
It reconstructs the work from the session log and the files, not from the author's summary,
and covers unreviewed intervals and earlier conclusions affected by later evidence. A restructuring is the same review with a
baseline copy as the prior record. On the researcher's request it reviews the sessions of a
period against the current record, which finds outcomes no session recorded and records that a
later session contradicted; it runs at a natural pause, never in the background. The main
agent assesses each finding and remains the only
writer; the researcher decides scope and contested interpretations.
[aitp-memory](skills/aitp-memory/SKILL.md#independent-process-review) lists the signals for
using it. Review at a handoff, session end or delegation, before outside reliance
on a recent change, or on request. After compaction first recover the task. Review
when a consequential change may be missing or later evidence affects earlier
findings. A solo-only handoff names any uncovered evidence or interval.
Antigravity desktop loads
the reviewer as a subagent. In Codex, give its instructions to a subagent
started without the conversation, or to a separate session. On Antigravity
remote, use the exported review prompt with an independent reader.

[`agents/aitp-reader.md`](agents/aitp-reader.md) is the independent reader: it sees only
what its mode allows and writes nothing into the research tree. In **claim** mode it checks
a stated claim by its own route without the derivation, choosing a check that a plausible
wrong formula would fail ([aitp-verify](skills/aitp-verify/SKILL.md#commission-a-second-read)).
In **route** mode it [tests a proposed direction](agents/aitp-reader.md#route-mode)
against the goal, adverse evidence and a competing explanation. In
**skill-trial** mode it applies a distilled Skill to a new case
([aitp-distill](skills/aitp-distill/SKILL.md#check-with-a-concrete-use)). It returns located
verdicts and any script it ran; the main agent remains the only writer. Hosts without
plugin-agent discovery use its instructions in a fresh subagent or separate session.

## Session reminders and the end-of-reply check

<a id="session-reminders"></a>

The optional [startup reminder](hooks/session-start.txt) points to
[aitp-memory](skills/aitp-memory/SKILL.md). Codex also reads it on resume, clear
and compaction. Its [compaction notice](hooks/post-compact.txt) prompts recovery
and a review only where the research record warrants it. Antigravity desktop
uses the startup reminder without the compaction notice.

The optional [reply check](skills/aitp-memory/references/tidy.md) runs through
[Codex hooks](hooks/hooks.json) or [Antigravity hooks](hooks.json). Codex
`UserPromptSubmit` and Antigravity's first `PreInvocation` of a turn remember its
boundary. A pending [decision](skills/aitp-human-brainstorming/SKILL.md#make-the-question-answerable)
gets one reminder. A changed main note over its soft size budget can prompt a
[consolidation offer](skills/aitp-memory/references/tidy.md#the-consolidation-pass)
at most once a week per topic. The researcher decides whether to proceed.

`Stop` asks for one follow-up only for a specific local Markdown link problem
in recorded edits. It does not scan the topic for recent timestamps. The agent
still checks its own shell and delegated work. Set `AITP_TIDY=off` to skip turn
tracking, transcript reads and reply checks while keeping the session reminder.
The Python hooks keep timing and pending cues under `~/.cache/aitp/` and write
nothing inside research topics.

Review new or changed Codex hooks through the host's native controls before
use. See [Codex hooks](https://learn.chatgpt.com/docs/hooks). Antigravity
desktop can omit its hooks with `--no-hooks`. Start a fresh session after updating.
Reminders do not guarantee Skill activation, crash recovery or scientific correctness.

## Gates for submissions, pushes and installs

Cluster submissions, pushes and installations are the researcher's decision unless the
request or an applicable standing agreement covers them
([aitp-memory](skills/aitp-memory/SKILL.md#close-the-task-visibly)). AITP adds no enforcement
hook: host-native, researcher-owned permission rules supply the gate. Configure them
explicitly; installing these Skills grants no permissions.

- **Antigravity** uses the host's own terminal sandbox and command approvals.
- **Codex:** [`assets/aitp-gates.rules`](assets/aitp-gates.rules) is an optional starting point.
  The researcher copies or merges it into their rules directory and replaces `cluster`
  with their host aliases; `codex execpolicy check` checks a command without executing it.

These are partial examples, not a sandbox or an exhaustive policy. Prefix rules do not
see inside a quoted remote shell command such as `ssh host "cd run && sbatch job.sh"`;
use the explicitly gated command form or the host's own broader permission policy.
Read-only commands such as `squeue` and `sacct` are not submission permissions. No rules
are installed automatically, and a historical permission is not a new authorization.

## Continue with the relevant guidance

Choose the Skill for the current question. Its links lead to optional details.
For example, changing a mesh uses [run guidance](skills/aitp-memory/references/numerical-assets.md).
A numerical question can [identify its branch or tested commit](skills/aitp-memory/references/source-checkouts.md#connect-a-numerical-question-to-its-code)
in Current work. The [development workflow](skills/aitp-memory/references/source-checkouts.md#choose-the-base-before-development)
uses the project's agreement for base selection, integration and any fork push.
A request to explain a reversal uses [research history](skills/aitp-memory/references/research-history.md).
When the starting evidence is an [AI conversation](skills/aitp-human-learning/references/external-ai.md),
check its claims before adopting them. Ordinary paper study needs none of these steps.

For a new or unfamiliar topic, use
[starting or organizing a topic](skills/aitp-memory/references/starting-a-topic.md).
Clarify consequential uncertainty before writing around it; use earlier answers
and proceed directly when the scope is clear.
The [example status](examples/README.md) explains the replacement of the former
teaching exercise by reviewable research examples.
[Asset guidance](skills/aitp-memory/references/local-assets.md) explains how the
README maps material folders and the main argument links detailed notes and their
assets. It offers optional layouts for new topics and shared development;
reuse established locations and create folders for agreed independent questions,
not as empty asset templates.
[Checks and moves](skills/aitp-memory/references/checks-and-moves.md) adds a topic
checker and a move script for whole-topic checks and multi-file moves, including links
that reach the topic from other folders.
For unfamiliar related work, [browse directory entries and note titles first](skills/aitp-memory/references/local-assets.md#browse-nearby-topics-and-shared-knowledge),
then search and read selected notes. Short scope descriptions help choose a note;
known useful links can be followed directly. Reuse the located context within the task.
Its [numerical guidance](skills/aitp-memory/references/numerical-assets.md)
distinguishes working source, optional worktrees, builds, tests and scientific
runs. General procedures live in the research Skill's
[domain library](skills/aitp-research/references/method-library.md), starting with
[developing LibRPA](skills/aitp-research/methods/librpa/developing-librpa/SKILL.md)
for source analysis and numerical development.
Codex can list nested methods directly. In Antigravity, follow the links
from the research Skill. The [LibRPA index](skills/aitp-research/methods/librpa/README.md)
also points to QSGW, cRPA, Oh My LibRPA and materials database guidance.
Research examples and unpublished evidence follow the author's publication
permissions; adding a general method does not publish its originating project.
After consequential work reveals a transferable choice, diagnostic sequence,
failure-prevention method or correction to a procedure, use `aitp-distill` to
create or revise a local Skill within scope. One worked case can support a
narrow method with explicit limits; do not wait for a separate request or
repeat failure. Insufficiently supported candidates stay in research notes.
See the [repository README](https://github.com/bhjia-phys/AITP-Research-Protocol/tree/v1.1.0)
for further usage guidance.

When a researcher has selected an exemplar author in their workspace, recover that
choice across sessions. A substantial new argument or reorganization reads the relevant
organization record and a matching original passage, then adapts a concrete decision
under checked assumptions. Routine prose edits need no fresh exemplar read. This guidance
supports reasoning and exposition; it does not certify imitation of an author's insight.
