# One research workspace in three storage modes

Start from the question, then locate its note and the evidence it uses.
The mode describes where the durable copy lives. A desktop can work on a
cloud project, and two agents can share a local folder. Choose a mode for
the relevant project or task independently of the host.

## Choose the working copy

Use the researcher's latest instruction, then the existing project agreement.
With no storage agreement, work locally. Do not ask for a mode on ordinary
tasks or create a settings file. A cloud account, remote session, Git remote
or manifest alone grants no permission to move, publish or delete files.

| Mode | Start with | At a natural pause |
| --- | --- | --- |
| **Local** | The existing folder. Read and edit ordinary files with the available tools. Git is optional. | Keep changes and any requested local backup on the chosen storage. No provider lookup, setup, sync, manifest or upload reminder is needed. |
| **Hybrid** | A working folder and an agreed shared copy. Compare the affected paths with their common base before importing edits. | Save only the agreed selection at the agreed event. Preserve divergent versions. Report what the next machine still lacks. |
| **Cloud** | The selected repository and revision in a fresh remote workspace. Start with the tracked note. Fetch required data selectively into scratch. | Verify that authorized changes reached durable storage. Name anything still confined to the session before it expires. A personal computer need hold no permanent copy. |

A local-only request suspends remote operations for its scope. If evidence is
missing, say which claim needs it and continue with the material at hand.
A temporary remote checkout can also be used with transfers disabled. Explain
its lifetime before relying on it for long-term retention.

## Find a file

Use the existing README as the map. For a new project, begin with the
question and its main note. The following example grows only as work needs it.

```text
research.md                         programme and standing decisions
README.md                           map of questions and shared material
knowledge/                          concepts, derivations and shared sources
screening/README.md                 family of related questions
screening/local-orbitals/
    research.md                     argument, current evidence and unresolved step
    notes/                          detailed calculations and derivations
    references/                     papers and source readings
    code/                           analysis specific to this question
    calculations/run-a/             inputs, report and retained outputs
    figures/                        figures used by this topic
    manuscripts/                    publication sources
screening/workspace/                code and runs used by several questions
```

Give an independent subquestion its own main note when it develops its own
argument. Link shared work from each user. Keep established locations, including
TeX notes. A single-folder topic works too. See [local research assets](local-assets.md)
for exceptions and [topic trees](topic-tree.md) for deciding what needs a branch.

Keep a stable path across storage backends. For example, under
`screening/local-orbitals/calculations/run-a/`:

| Relative file | Local | Example shared placement |
| --- | --- | --- |
| `README.md`, input, analysis script, small result table | Project folder | Private Git repository |
| `response.h5`, final plot or PDF | Same folder or linked local archive | Mapped Drive location or indexed member of a bundle |
| Temporary build and scratch data | Rebuild when needed | Recreate in the execution environment |

Use a recorded path mapping for exceptions. Resolve an absent linked asset
through the existing [evidence records](cloud-storage.md) only as needed.
For reuse, identify the run, source revision, inputs, units and intended
quantity. Check the actual bytes before reanalysis. Do not replace a missing
file with the latest file of the same name.

## Change modes safely

- **Local to shared.** Select the material needed to continue one question.
  Review rights, scope and destination. Preserve originals, publish only
  authorized material, then verify the remote revision and retained objects.
- **Hybrid to Cloud.** Identify unique local files, ignored outputs, external
  code, credentials needed by the host and paths that depend on a workstation.
  Keep credentials outside the repository. Use the recovery test below before
  declaring a question independent of a particular machine.
- **Cloud to Local.** Recover the chosen revision and required evidence into
  a new folder. Verify links and digests there. Keep unselected data remote
  and preserve both sides of a conflict. Stop remote actions when requested.

Mode changes do not authorize cleanup. Keep an independent recoverable copy
of irreplaceable work. A Git repository of scripts and a Drive folder of
different raw files together hold one dataset.

## Test a handoff

1. Start in an empty environment with no workstation mount, local cache,
   desktop hooks or initialized submodule. Open the selected revision and
   follow its instructions. In [a hosted session](antigravity-remote.md)
   use the repository's portable Skills when present.
2. Recover one question, its latest conclusion and open check from the note.
   Find the script, input and data that produced a specific result.
3. Verify the [selected recovery](../../aitp-cloud-storage/SKILL.md#verify-and-recover)
   into scratch. For an archive check the required member too. Record missing
   or local-only items and the exact tests they block.
4. Recompute the chosen observable with the original conventions and compare
   it with the retained reference at a justified tolerance. For example, match
   spin and frequency before comparing an interaction average.
5. Report separately which notes were readable, which files were recovered,
   which results matched, and whether an authorized change was seen from a
   second clean session. Do not create an upload just to test access.
