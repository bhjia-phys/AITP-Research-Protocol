---
name: aitp-cloud-storage
description: Handle requested backups, selective recovery and agreed Hybrid or Cloud handoffs. Compare selected evidence across machines. Ordinary Local research needs no storage setup or provider access.
---

# Work across machines without losing evidence

Use [memory](../aitp-memory/SKILL.md#the-research-cycle) for the question and
the owning note. The bundled helper operates on local files. The host performs
any live [provider operations](references/google-drive-backends.md).

First resolve [Local, Hybrid or Cloud](../aitp-memory/references/workspace-modes.md).
A local-only task stays offline for storage, including metadata checks.
For an explicit local backup use the archive helper with a separate local
destination. In a hosted workspace, temporary files can disappear at session
end. Verify the durable copy before describing a handoff as complete.

## When to use Google Drive

Use Drive when the researcher names it or the project assigns the relevant
material to Drive. Resolve the workspace, account, folder and relative path
from the request, existing agreement, storage guide and manifest. A connected
account or a mirror layout alone grants no upload permission. Apply the same
decisions to another designated store. Respect offline and local-only requests.

| Moment | Action |
| --- | --- |
| Resume work, discuss physics, review progress or edit text | Start with the note, Git files and run report. If they answer the question, make no Drive call. A thin checkout alone needs no sync. |
| Asked where a remote copy is, whether it is still backed up or whether another machine can get it | Look up the declared object and check live metadata, even if a local copy exists. For an inventory question about the recorded state alone, read the manifest. Neither request downloads payloads or edits records. |
| Asked to read a particular Drive version, or analysis needs a missing input, source PDF, figure or run | Resolve the exact version. Reuse verified matching bytes when possible. Otherwise fetch the smallest sufficient file or indexed archive to scratch, verify it and read only what the task needs. Restore into the worktree only for a requested restoration or agreed setup. |
| A retained run closes, a final figure or PDF changes, or a new dataset becomes evidence | Check changed, stable assets against the project's [placement rules](../../assets/placement-rules.json) and existing coverage. Back up eligible changes under the agreement below. Skip verified duplicates, files still being written, caches and transient builds. |
| Before switching machines or releasing temporary storage | Check dependencies of the next step and any at-risk unique outputs. Report unresolved gaps. A handoff alone grants no upload, deletion or sharing permission. |
| Asked to perform a restore drill | Read back the selected bytes to a clean destination and test them. For a scientific reproduction, also rerun the relevant calculation or analysis within scope. |

For an explicit cloud backup or an existing standing instruction covering the
event, selection and destination, carry out the covered upload without asking
again. A local backup stays local. Otherwise flag important uncovered files
as pending and resolve only the missing choice before sending anything.
Do not turn a status check, ordinary reply or Git commit into a sync. These
decisions run during the task, with no background watcher.

For a split workspace keep notes, inputs, scripts, small tables and reports
in Git. Use the agreed mirror for retained binary outputs, PDFs and media.
Preserve the project's path-to-object mapping, including archive members.
Keep prior versions and originals intact. A storage request does not imply
Git publication, permission changes or cleanup.

## When to publish a research checkpoint

Save edits in the working copy as you go. For **Local**, stop there unless
local versioning or a backup was requested. The following preview and
publication steps apply only to a requested or agreed shared handoff.
A checkpoint is a unit another session can use, including a checked negative result.

| Event | What to keep |
| --- | --- |
| A derivation, decision or reading reaches a conclusion | Record the assumptions, argument, evidence and next unresolved question in the owning note. |
| A script or input set passes a meaningful test | Keep the source, exact inputs, environment requirements, test and small result together. Include source under `workspace/` and `calculations/` when it belongs to the project. |
| A run starts or changes state | Record the run ID and reproducible inputs if relevant. Leave growing files alone. Group routine progress updates. |
| A result is checked or a manuscript version closes | Preserve accepted output, version and checksum. Link the script and compact table or TeX source in Git. |
| A session may disappear, a machine switch is imminent or work is blocked | Check for unique unfinished work. Mark it provisional and record how to resume. Preserve an authorized private draft separately if needed. Never present provisional work as validated. |

1. Identify the owning checkout, intended private branch and agreed scope.
   Check for remote advances and concurrent local edits. A separate local
   research directory may have no Git history. Compare selected paths against
   the checkout and the last shared revision. Resolve divergence before
   copying. Missing files on a thin host imply no deletion.
2. Preview the exact changes with the [bundled helper](scripts/cloud.py).
   Check the affected topic, sources, test results, staged diff and sensitive
   material. Keep generated trees, credentials and machine-only paths out of
   both stores. A size threshold alone cannot decide which evidence matters.
3. For mixed changes, verify retained Drive objects first and then record
   the ID, path, member and digests with the Git checkpoint. If an upload is
   blocked, preserve the original and mark the dependency pending. A useful
   partial handoff may still be published within scope with that limitation.
4. At each completed checkpoint, promptly push only the reviewed paths covered
   by the current request or a standing instruction for that target and event.
   Check the remote branch tip after pushing. Stop on divergence and reconcile
   without force. A permission for one checkpoint expires with that delivery.
   For work outside scope, report exactly what remains local. No background
   listener, periodic upload or publication on every save is implied.

### Preview a handoff

Use the installed path to `scripts/cloud.py` as `$tool`. Run at the Git
checkout root, or supply explicit files in an unversioned project. To compare
a separate working directory, name only the files that belong to the task.

```sh
python "$tool" --root "$root" checkpoint
python "$tool" --root "$root" checkpoint --source "$other" topic/run.py topic/data/output.h5
```

The default lists Git changes, including staged and untracked files. Pass
ignored artifacts explicitly. A review suggestion grants no transfer permission.
The helper compares named files up to 500,000 bytes. Larger files require a
separate digest check. For a dirty destination or different bytes, inspect
both versions against their common base. A missing file never requests a
deletion. This preview does not contact either remote or check for secrets
inside files. Check the actual remote tip before integrating.

## Find the exact evidence

1. Locate the actual workspace root, current branch and revision, local edits,
   owning Current work entry and run report. Check both the code revision and
   the inputs behind a result. Match the run, relative path and digest across
   hosts. A more recent file with the same name may be a different calculation.
2. Read the relevant section of `CLOUD.md` or the workspace manifest. The
   bundled [helper](scripts/cloud.py) works without a workspace sync script.
   In the examples, `$tool` is its absolute path, `$root` the workspace,
   `$store` a separate local staging directory and paths use forward slashes.
   Use the host's Python 3.8+ interpreter.
3. Read the tracked report before fetching raw data. Tell the researcher what
   can be answered from it and which check needs the original bytes. Preserve
   links to absent assets. Do not silently fall back to another run.

```sh
python "$tool" --root "$root" status --summary
python "$tool" --root "$root" status --hash-local topic/calculations/run-a
```

Status reads `drive-manifest.json` or `.aitp/cloud-manifest.json`. It reports
local presence or digest agreement separately from the declaration. No manifest
is needed to back up or restore an AITP archive. See [evidence states and
handoffs](../aitp-memory/references/cloud-storage.md) for ambiguous records.

To compare a provider readback, run `status --summary --metadata FILE` with
the provider's actual JSON response or array of responses. Keep only `id`,
`size`, `sha256Checksum` (or `sha256_checksum`) and `trashed` if available,
in temporary storage. Do not generate this evidence from the manifest.
`supplied_metadata` counts matched objects by type and reports unchecked
objects separately. Incomplete or conflicting supplied matches exit nonzero.
`remote_checked` stays false because the helper itself makes no live request.
An archive match does not verify a particular member. Include the time of
the provider observation when reporting a status.

## Back up an agreed selection

Select only stable files covered by the agreement. For a results-only backup,
retain the input and report references locally and send only the eligible
outputs. Check the preview for other people's data, credentials, transient
files and unfinished checkpoints.
Use a local directory outside the checkout (on POSIX, with hard links). Preview by default.
Repeat with `--apply` for an authorized write.

```sh
python "$tool" --root "$root" backup --store "$store" topic/calculations/run-a topic/notes/model.md
python "$tool" --root "$root" backup --store "$store" topic/calculations/run-a topic/notes/model.md --apply
```

The helper streams a regular uncompressed tar with complete relative paths
and an index of SHA-256 digests. It rechecks source contents, verifies members
and publishes under the archive's SHA-256. Repeating the same selection reuses
the same bytes. Changed data creates another archive. Allow space for an extra
copy. This is a content backup of regular files. Git retains executable bits,
history and empty-directory conventions. The helper rejects links, special
files and common secret locations. Review the actual selection for other secrets.

For a cloud backup, transfer that exact archive to the agreed destination using
[the host's storage adapter](references/google-drive-backends.md). Check the
remote object, size and SHA-256. After readback, record the relative paths,
object ID or version, trusted digest, Git revision and check time in the
authorized inventory or run report. If registration is unavailable, return
these details privately and distinguish an unindexed upload from a usable
entry. Do not mark a local archive as uploaded.
The helper never deletes originals, sends files,
edits a shared manifest, stages Git changes or publishes notes.

## Verify and recover

Obtain the expected digest from a trusted receipt independent of the download.
Use the Git checkout root for each branch. Back up different branches separately
even when the relative paths coincide. The archive records the source branch
and HEAD for a Git root. Restore refuses a different Git branch or revision.
For an empty destination supply `--expect-commit FULL_HASH` when known.
With no target checkout, `checkout_matched: false` means the identity was not
tested against a checkout. Verify the input, report and output together before
transplanting a single file. Uncommitted changes and unversioned runs can
share the same HEAD. Compare their actual input digests too.
Use a fresh empty checkout or a temporary directory for a restore drill. All
restore commands preview by default. Add `--apply` only for the intended write.

```sh
python "$tool" --root "$root" verify --archive "$download" --sha256 "$expected"
python "$tool" --root "$root" restore --archive "$download" --sha256 "$expected" topic/calculations/run-a
python "$tool" --root "$root" restore --archive "$download" --sha256 "$expected" topic/calculations/run-a --apply
```

For an existing Drive mirror, first download the exact file, role slice or
bundle to scratch. Use its real manifest key. Recover only the required paths.
For analysis in isolation, place a copy of the trusted manifest at its
usual relative path in a temporary root (`$scratchRoot`). After successful
preview, a direct file can be read in scratch. For archive members repeat
with `--apply` at that same temporary root to extract the selected files.

```sh
python "$tool" --root "$scratchRoot" recover --source "$pdf" topic/references/paper.pdf
python "$tool" --root "$scratchRoot" recover --source "$tarball" --slice "$key" topic/calculations/run-a/output.h5
python "$tool" --root "$scratchRoot" recover --source "$tarball" --bundle "$key" knowledge/library/paper.pdf
```

The helper checks the container and requested members, stages only verified
bytes, checks all selected destinations and creates only absent files. A match
is reused. On a conflict keep both versions separate and compare with their
common revision and run inputs. Never choose a winner by timestamp. A failed
publish may leave verified files from earlier in that operation. Inspect and
retry safely. Do not use forced overwrites or bulk sync to resolve a conflict.

After restoring, reopen the requested material and repeat the relevant check
from [aitp-verify](../aitp-verify/SKILL.md#trace-the-numbers). State exactly
what was read back and what remains unchecked. A cleanup request requires
separate scope, a verified recoverable replacement and a reliable check that
the file is untracked and unchanged. A path, ID, upload message, local hash
or stale slice marker alone never suffices.
