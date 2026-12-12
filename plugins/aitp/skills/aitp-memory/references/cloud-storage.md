# Split Git and cloud-mirror storage for research topics

Use this when a research workspace keeps lightweight text and code in Git (for example GitHub) while mirroring heavy files (literature PDFs, compiled manuscripts, figures, and large numerical outputs) to cloud storage (such as Google Drive) at matching relative paths. Operational commands and Drive backend steps live in [aitp-cloud-storage](../../aitp-cloud-storage/SKILL.md).

## 1:1 path mirror and manifest

Cloud storage mirrors the topic and [asset placement](asset-placement.md) role folders (`<topic>/<role>/...`) 1:1 with the local checkout, while `.gitignore` prevents heavy binaries from entering Git. A fast bootstrap `bundles/` archive tier may coexist on the remote alongside the per-role mirror tree.

The machine-readable tier definitions live in [placement-rules.json](../../../assets/placement-rules.json) under `storageTiers` and `roleStorage`:
- **`git`:** `research.md`, `README.md`, `CLOUD.md`, `story.md`, `notes/`, `plan/`, `archive/`, `code/`, TeX sources, small summary tables, launch scripts, and `report.md`.
- **`remote-mirror`:** `references/*.pdf`, compiled `manuscripts/*.pdf`, large `figures/` media, `reports/*.pdf`, and heavy `calculations/<run>/` or `data/` outputs.
- **`ephemeral-local`:** non-portable `builds/`, `.venv/` or conda environments, caches, and compiled binaries kept local-only.

## Visibility from Git without polluting research.md

Keep `research.md` focused strictly on the scientific question, assumptions, derivations, evidence, and `Current work`. Put the per-role cloud inventory, checksums, Google Drive URLs, and selective sync commands in `<topic>/CLOUD.md`, linked in one line from `<topic>/README.md`.

When recovering a topic in a thin checkout or cloud container:
- Read `<topic>/CLOUD.md` or the workspace manifest (`drive-manifest.json` / `.aitp/cloud-manifest.json`) to separate `remote-only` assets from genuinely missing files, and `local-archive-only` files from assets already uploaded to the cloud.
- Never remove a link to a cloud-mirrored asset merely because it has not been pulled locally. Both workspace checks and `check_topic.py` treat manifest-listed paths as valid `remote-mirrored` assets rather than broken links.
- Never report uninspected numbers from an unpulled remote binary as checked locally; state what the Git-tracked `report.md` establishes offline and pull selectively when verification or reanalysis needs the underlying binary.

## Checkpointing and closing in a cloud session

Keep lightweight reproduction context in Git beside every remote-mirrored output: input parameters, launch script revision, summary table, remote path, and digest. Multi-file numerical runs should be archived per run (`calculations/<run>/`) before upload rather than pushing hundreds of individual small arrays. Run link, size, and secret checks before `git push` so binaries and credentials never enter Git history.
