---
name: aitp-cloud-storage
description: Manage AITP research topics across split GitHub (lightweight reasoning, TeX, and code backbone) and Google Drive / Google Cloud (1:1 AITP-mirrored PDFs, figures, manuscripts, and heavy numerical outputs). Use when inspecting or syncing a topic's cloud assets, initializing a new topic's cloud folders and CLOUD.md map, selectively pulling or pushing per-role or per-run files, freeing cloud-container disk space (dehydration), or recovering remote-only evidence.
---

# Manage split Git and cloud storage for research topics

Use this inside [aitp-memory's research cycle](../aitp-memory/SKILL.md#the-research-cycle) whenever a workspace splits lightweight versioned reasoning (Git / GitHub) from heavy assets and literature PDFs (Google Drive or cloud object storage). Read [the storage design note](../aitp-memory/references/cloud-storage.md) for the memory contract and [Google Drive backends](references/google-drive-backends.md) for CLI and quota details.

## Keep the 1:1 AITP split clean

Follow the three tiers in [placement-rules.json](../../assets/placement-rules.json):

- **Git (`git` tier):** `research.md`, `README.md`, `CLOUD.md`, `notes/`, `plan/`, `archive/`, `code/`, `manuscripts/*.tex`, run scripts and `calculations/<run>/report.md`, small summary `.json`/`.csv` tables, and the workspace manifest (e.g. `drive-manifest.json`).
- **Cloud mirror (`remote-mirror` tier):** `references/*.pdf`, compiled `manuscripts/*.pdf`, large `figures/` or media, `reports/*.pdf`, and heavy `calculations/<run>/` or `data/` outputs (`.h5`, `.hdf5`, `.npz`, `.npy`, `.dat`, `.csr`, archives), stored on Google Drive at the exact **1:1 relative path** `<topic>/<role>/...` and kept out of Git via `.gitignore`.
- **Host-only (`ephemeral-local` tier):** compiled `builds/`, `.venv/` or conda environments, caches, and external upstream checkouts recorded in `repos.yaml`. Do not commit them to Git or mirror them to Drive.

Keep scientific reasoning in `research.md` clean and free of cloud housekeeping logs. Put the per-role inventory, SHA-256 checksums, direct Google Drive folder/file links, and selective pull commands in `<topic>/CLOUD.md`, linked in one line near the top of `<topic>/README.md`.

## Recover and inspect before assuming files are missing

When resuming a topic in a thin checkout or cloud container (such as GitHub Codespaces):

1. Inspect `<topic>/CLOUD.md` or run `python tools/drive_sync.py tree <topic>` and `python tools/drive_sync.py status --topic <topic>`.
2. Treat unpulled assets listed in `drive-manifest.json` (`remote-only` or `remote-mirrored`) as **available in cloud storage**, never as broken links or deleted research; use `check_topic.py` / workspace link checks, which recognize manifest-backed paths.
3. Read Git-tracked evidence (`report.md`, `summary.json`, `.tex`, derivation notes) first. Do **not** cite uninspected numbers from a `remote-only` binary as directly checked locally — pull the specific file, run, or role when verification or reanalysis needs the raw bytes.
4. Assets marked `local-archive-only` exist only in a named workstation archive and have not yet been uploaded to Drive; state that boundary honestly and do not claim they are on cloud storage.

## Initialize a new topic on Google Drive

When starting a persistent new topic or branch that needs heavy storage:

1. Establish `<topic>/research.md`, `<topic>/README.md` (following [starting or organizing a topic](../aitp-memory/references/starting-a-topic.md)), and link it from root `README.md` and `research.md`.
2. Run `python tools/drive_sync.py init-topic <topic>` to create `<topic>/CLOUD.md` and mirror the canonical role folders (`references`, `manuscripts`, `calculations`, `data`, `figures`, `reports`) under the Drive root (`Theoretical-Physics/<topic>/`), recording folder IDs in `drive-manifest.json`.
3. If running in a shell sandbox where only top-level `gdrive` commands carry OAuth credentials, run the printed `gdrive mutate mkdir` commands and register the folder IDs cleanly.

## Selectively pull, push, and register assets

Operate at the finest useful AITP grain (single file, run directory, or AITP role) rather than downloading the entire archive:

- **Pull selectively:**
  - Single file or subpath: `python tools/drive_sync.py pull <topic>/<role>/<subpath>`
  - One AITP role slice: `python tools/drive_sync.py pull --topic <topic> --role <role>`
  - Whole topic or bootstrap snapshot: `python tools/drive_sync.py pull --topic <topic>` (or `--group knowledge-library-other` / `all` for compressed `bundles/`)
  - Inside Antigravity when child processes lack OAuth injection, fetch the archive or file with bare `gdrive readonly download <DRIVE_ID> --out <local_file>` and extract with `python tools/drive_sync.py extract --slice <topic>/<role> --archive <local_file> [--prefix <subpath>]`.
- **Push heavy outputs cleanly:**
  - Place new scripts, configs, and raw outputs inside their canonical AITP path (e.g. `<topic>/calculations/<run>/` or `<topic>/references/`), keeping lightweight scripts, parameters, and `report.md` tracked in Git.
  - Archive multi-file numerical runs or binary trees (`--archive`) rather than uploading hundreds of tiny files individually:
    `python tools/drive_sync.py push <local_path> --archive` (topic and role are inferred from `assets/placement-rules.json`, or pass `--topic` / `--role` explicitly).
  - Inside Antigravity when `gdrive` requires top-level shell invocation, run `gdrive mutate upload <file> --parent <ROLE_FOLDER_ID>` followed by `python tools/drive_sync.py register <local_path> --drive-id <ID> [--topic T --role R]`.
  - Paste the emitted provenance line (Drive path, URL, size, SHA-256 prefix, and what `report.md` establishes offline) into the owning calculation report or note, and commit updated `drive-manifest.json`, `<topic>/CLOUD.md`, and `STORAGE.md` to Git.

## Dehydrate disk-limited cloud environments and close safely

In cloud containers with limited disk (such as Codespaces) or after finishing a local inspection:

1. Never delete Git-tracked files or unverified local outputs.
2. Run `python tools/drive_sync.py dehydrate <aitp_path>` — it refuses Git-tracked paths, verifies the local SHA-256 matches `drive-manifest.json`, and deletes only verified remote-backed local copies, switching their local status back to `remote-only` while preserving Git links and `CLOUD.md`.
3. Before switching machines or closing a cloud session: run `python tools/drive_sync.py render-index` (if manifest entries changed), `python aitp/plugins/aitp/skills/aitp-memory/scripts/check_topic.py <topic>`, and workspace secret/size checks before `git push`.

## Guardrails

- Never force binaries, PDFs, `.tar.gz`, `.h5`, `.npz`, or credentials (`credentials.json`, `token.json`, `.env`) into Git history.
- Keep `CLOUD.md` link-safe: write unpulled local paths in inline backticks instead of relative Markdown links, and link live Google Drive URLs with `https://...` so topic link checkers never see false broken links.
- Respect external API quotas: list/check before re-uploading so duplicate files are not created on Google Drive, and ask before overwriting or deleting remote cloud files outside an already authorized upload.
