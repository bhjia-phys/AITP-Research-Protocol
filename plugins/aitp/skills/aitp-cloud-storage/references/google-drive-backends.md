# Provider adapters for AITP backups

Keep provider access separate from [local verification and recovery](../SKILL.md).
Select the adapter available to the current host. Check its live help, identity,
scope and target folder before a transfer. Do not install a tool or change an
account to answer a status question.

## Existing workspace

If a workspace has a sync helper, check its actual commands and manifest version.
For a slice, use the key containing the exact path, expected archive SHA-256,
member path, file size and file digest. A direct download or an existing
bootstrap bundle may be cheaper. Check the size before a large transfer.
Do not assume a selective pull, role creation, remote registration or deletion
is implemented. Use a scratch download and the bundled recover command if
an adapter would replace working files.

## Google Drive

In Antigravity Remote Agents, check the project's attached Drive resources
and the remote Google Drive plugin first. Use the native read surface for
an attached paper. For a current backup check request live object metadata.
Use shell tools only when actually available in this environment. A local
desktop mount, local OAuth session or desktop plugin does not establish
remote access. A viewer URL cannot be passed to the archive helper as bytes.

Choose the [operation](../SKILL.md#when-to-use-google-drive) first. Use the
host's Drive connector or its authenticated CLI. For a split workspace,
resolve the topic and role from the existing map. Prefer a recorded object
ID. If needed, search within the agreed folder and match the run and version.
Treat a local-only record as local until separate evidence establishes a copy.

**Check availability.** Read the ID, parent, trash state, type, size and
available checksum of the actual target, resolving shortcuts. Compare with
the trusted entry. An inaccessible object is unconfirmed. A missing digest
limits what a metadata check establishes. Do not download an archive to
answer a status question. An unindexed archive cannot locate a specific member.

**Read content.** Confirm the requested version and prefer a direct file,
then the smallest known slice covering the path, then a suitable bundle.
For binary recovery, materialize the original bytes in scratch and verify
SHA-256 against a trusted receipt, even if provider metadata matched. Verify
the member separately. A file reference alone is not a completed download.
Use the host's native document reader for a Google document. An export cannot
substitute for the original bytes of a stored binary.

For authorized backup, keep the content-addressed archive name in the chosen
folder. Reuse only an exact verified match. A name collision, ambiguous parent
or different digest stops the upload. On timeout look up the object before
retrying. Read back the object and retain its stable ID and expected digest.
If the provider omits SHA-256, use a fresh download for the agreed integrity
check or report verification pending. Keep the source and previous versions.

Some hosts inject credentials only for a top-level command. Use that supported
transport directly, with no credential copying. Pass the downloaded file to
the AITP helper. Keep the original archive for registration and readback.
Repacking a directory can change the archive hash.

## Configured rclone or object storage

Use the existing named remote and exact object key. Prefer an immutable object
or create-only operation, with versioning where available. For a mounted
cloud directory, seal the archive in separate local staging first. An upstream
sync indicator or a file in a local mirror does not verify provider persistence.
Check the actual provider object and use a fresh download for a restore drill.
If no adapter is available, keep the verified local archive, state that remote
transfer remains pending and continue work that does not depend on it.
