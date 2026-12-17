# Reuse a source checkout

A new question, run, machine, date or chat does not call for another clone.
Follow the researcher's chosen source and the project README. For a plain
source folder, check the files and keep using it. Git remains optional.

For Git work, check the actual root, branch or detached HEAD, revision and
pending edits before writing. Resolve the intended fork, upstream and base.
Verify fetch and push destinations separately before publication. Inspect
the relevant existing branches and worktrees for the same change. Check the
path in the session that will edit it, especially after a move or handoff.

| Need | Default action |
| --- | --- |
| Read an older implementation | Use `git show` or `git diff` at the recorded revision. Keep the active checkout in place. |
| Change a mesh, input, thread count or build option | Reuse compatible source. Separate outputs and incompatible builds. |
| Resume a fix or revise its PR | Reuse its branch and owning checkout after checking for concurrent edits. A remote branch alone need not imply a new clone. |
| Isolate concurrent edits or an incompatible base | Prefer an existing suitable worktree, then a linked worktree at the agreed base under the host's placement rules. A fixed comparison can use detached HEAD. |
| Need an independent repository | Use a separate clone when isolation requires it, for example on a host without the shared object store. Keep its distinct role clear. |

Keep one usual development location per repository and host where practical.
Preserve separate roles for frozen sources, publication and active experiments.
Never select a winner among conflicting copies by directory name or timestamp.
If the choice matters and the available evidence cannot resolve it, explain the
specific conflict before edits. Do not create a backup branch on every retry.

## Compare existing copies

For one checkout, `git worktree list --porcelain`, `git branch -vv` and
`git status --short` usually suffice. For several trusted local roots of
**one repository**, the optional [checkout check](../scripts/check_checkouts.py)
compares local heads and groups linked worktrees by common Git directory.
From the memory Skill directory, for example:

```sh
python scripts/check_checkouts.py --branch main /path/to/dev /path/to/review
```

Omit `--branch` to compare all local names. Only named roots get a status
check. An error leaves the check incomplete. A clean status excludes ignored
files. The report uses local Git data and cannot establish ownership, remote
coverage or permission to remove anything. Do not run a workspace-wide scan
for a routine edit.

## Finish or resume a change

At a pause, identify the checkout to resume, branch or revision, pending
edits and any reason to keep an extra copy. Use the existing handoff or run
report. Update the project README only when a lasting source role changes.
A tested run keeps its original source and executable provenance even after
the development branch moves. No separate register or periodic job is needed.

For a requested inventory, separate local branches per shared repository,
independent clones, remote-tracking caches and live remote heads. Compare
exact tips and ancestry against the intended destination. Label unavailable
checks. A closed PR can leave unique commits. A revert can leave a merged
commit in history while removing its code. Compare trees or the relevant
patches when content matters.

Treat cleanup as a separate decision. Before an authorized removal, recheck
the exact ref, its retained history, live PRs, scripts and run dependencies,
registered worktrees and local changes, including untracked or ignored
assets. A stale path may belong to another host. Leave unresolved items in
place. Never infer permission to delete, prune, publish or rewrite history
from an inventory, a handoff or a completed experiment.
