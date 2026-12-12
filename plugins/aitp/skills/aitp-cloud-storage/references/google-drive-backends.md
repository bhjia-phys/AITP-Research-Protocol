# Google Drive and Cloud Backends

`aitp-cloud-storage` keeps one workspace manifest (`drive-manifest.json`) and one 1:1 `<topic>/<role>/` directory layout across three execution backends. Choose the backend matched to the host.

## 1. Google Antigravity (`gdrive` CLI)

Antigravity installs the `gdrive` CLI and injects the user's OAuth credentials only when `gdrive` is invoked directly from the shell (`run_command`), not when spawned as a child process inside Python (`no credentials found`).

- **Read vs. mutate:** Always inspect with `gdrive readonly ls <folder_id> --json`, `gdrive readonly tree <folder_id>`, `gdrive readonly info <id>`, or `gdrive readonly url <id>`. Use `gdrive mutate mkdir`, `gdrive mutate upload`, or `gdrive mutate update` only after confirming the target does not already exist with the expected byte size.
- **Two-step shell + Python workflow:**
  1. Download or upload via bare `gdrive` in the shell (verify remote existence on retry with `readonly ls` so interrupted uploads never create duplicate Drive copies).
  2. Hand off to `drive_sync.py extract` (SHA-256 check + safe extraction) or `drive_sync.py register` (updates `drive-manifest.json`, `<topic>/CLOUD.md`, and `STORAGE.md`).
- **Quota and bundle sizing:** Shared Drive API query quotas (`403 rateLimitExceeded`) and transient `502` responses occur under rapid parallel requests or multi-hundred-MB single-stream uploads. Keep slice archives around or below 200–250 MB, limit concurrent uploads to two workers, and retry with exponential backoff (`15s, 30s, 45s, 60s...`).

## 2. Linux Servers, Laptops, and Codespaces (`rclone`)

On standalone workstations, HPC login nodes, and GitHub Codespaces where Antigravity's OAuth wrapper is absent, configure [`rclone`](https://rclone.org/) once with a Google Drive remote named `gdrive`:

```sh
rclone config          # create remote named "gdrive" scoped to Drive
python tools/drive_sync.py status
python tools/drive_sync.py pull --topic quantum-chaos --role manuscripts
```

When syncing large batches with `rclone`, pass throttling flags such as `--tpslimit 8 --transfers 2` if Google Drive returns rate-limit responses.

## 3. Google Cloud Storage (`gsutil` / `gcloud storage`, optional scale-out)

If numerical datasets exceed convenient Google Drive file operations (multi-terabyte sweeps or cluster checkpoints), keep the identical AITP relative path layout inside a GCS bucket (`gs://<bucket>/<workspace>/<topic>/<role>/...`), record exact `gs://...` URIs, byte sizes, and checksums in the same per-topic `CLOUD.md` and `report.md` provenance entries, and apply object-versioning or nearline lifecycle policies on the bucket rather than splitting the directory convention.
