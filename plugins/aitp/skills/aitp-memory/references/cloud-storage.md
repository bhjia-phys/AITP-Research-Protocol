# Cross-machine research and storage

For [Hybrid or Cloud](workspace-modes.md) projects, Git commonly holds the reasoning, code, scripts, parameters, small tables and
run reports. Heavy data, PDFs and compiled artifacts can live in remote storage.
Builds, environments and caches normally stay local. Follow existing locations
and [placement rules](../../../assets/placement-rules.json). A new workspace
does not need a cloud account or a specific layout.

## Decide what is actually known

Use [when to check, fetch or store](../../aitp-cloud-storage/SKILL.md#when-to-use-google-drive)
at the point of need, when closing a retained run and before a cross-machine
handoff. Keep these observations distinct.

| Observation | What it supports |
| --- | --- |
| An old path list names a file | A lead to investigate. No confirmed remote location |
| An entry is pending, incomplete or contradictory | An unresolved dependency |
| Explicit local-archive-only, even if another list includes the path | Recover from the named workstation archive. Do not claim a cloud backup |
| A file has a direct reference or belongs to a declared slice or bundle | A candidate remote source. The link checker cannot verify the provider |
| Provider readback matches the trusted object ID, size and digest | Remote object metadata matches. Archive members have not yet been restored |
| A local file matches its expected digest | Those exact bytes are present locally |
| A restore into a clean destination succeeds | The selected content was recoverable from that source at the time of the drill |
| A quantity was recomputed from those bytes | Report the tested quantity, method and limitations |

When a reading only needs a report, cite the report and its scope. Do not
promote archived claims to independently checked results by copying files.
Never repair an apparently missing scientific link just because a checkout
is thin. Investigate an incomplete or conflicting declaration.

## Resume or transfer work

Recover the owning question, Git revision, uncommitted differences, relevant
run and last supported finding. Identify the smallest missing input that
could change the next inference. Continue independent reasoning or local
checks while access is unavailable. Do not restart an expensive calculation
merely because raw output is elsewhere.

For an authorized shared checkpoint, freeze writers or choose a stable run.
Keep a separate immutable archive per selection and a trusted digest outside
the archive. Only one writer integrates a shared note or inventory. Check the
base revision again before integration. If it moved, compare both edits with
the base and preserve conflicts for explicit resolution. An edited manifest
and a successful file transfer are separate facts.

Use an existing inventory such as `CLOUD.md` or the run report for storage
details. Keep the scientific implication and the next authorized step in the
owning note. At [handoff](handoffs.md), give only the revision, unresolved
changes, exact evidence location, expected digest and last verified action
needed to resume. Do not send credentials, signed URLs or private material
outside the agreed scope. No routine new log files are needed.
