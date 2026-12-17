# Reuse a source checkout

A new question, run, machine, date or chat does not call for another clone.
Follow the researcher's chosen source and the project README. For a plain
source folder, check the files and keep using it. Git remains optional.

For Git work, check the actual root, branch or detached HEAD, revision and
staged, unstaged and untracked changes before writing. Look for an active
merge or rebase. Read the applicable `AGENTS.md` or project guidance and
recover the researcher's agreement, including any local-only or review limits.
Inspect the relevant existing branches and worktrees for the same change.
Check the path in the session that will edit it, especially after a move or handoff.

| Need | Default action |
| --- | --- |
| Read an older implementation | Use `git show` or `git diff` at the recorded revision. Keep the active checkout in place. |
| Change a mesh, input, thread count or build option | Reuse compatible source. Separate outputs and incompatible builds. |
| Start a distinct code change | [Check the base](#choose-the-base-before-development) and use one task branch when the project follows a branch workflow. |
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

## Choose the base before development

For a project with a personal fork, identify the local integration branch,
personal repository and upstream, if any, by owner and repository. Resolve
the real branch names and all fetch and push destinations. An `origin` can
point at the official repository. Check each dependency separately.

When the project calls for live comparison and remote reads are authorized,
verify the remote tips before editing. Use the hosting service or
`git ls-remote --symref` and compare available commits with
`git rev-list --left-right --count A...B`. Check the existing task branch
against local main, local main against the personal branch, and the personal
branch against upstream. Report the tips, unique commits on each side and
the material differences. If a required comparison is unavailable, explain
the gap and defer that base choice. Cached refs can be stale.

When alignment is needed, explain the options and recommend one. A branch
only behind can fast-forward. A merge can retain published history. A rebase
rewrites commits and may suit private work. A controlled comparison may
keep its old base. Where the researcher reserves synchronization or rebase,
wait for their choice before changing the base or starting dependent work.
Reuse a decision for the same tips and scope. With the base settled, start
one task branch at the agreed commit or resume its existing owner.

## Connect a numerical question to its code

In the owning [Current work](../../aitp-writing/references/research-note.md#current-work)
entry, give one short code pointer when the answer or next action depends on
a particular implementation. Identify the repository and branch for live
development, with the observed commit when available. For a detached build
or archive use the pinned commit or available source identifier. Link the
specific checkout when copies differ and the patch for uncommitted changes.
Mark any unknown revision. If several repositories matter, name each role
and link the exact combination in the run report.

Refresh the pointer when the work changes branch, is rebased or is integrated.
At closure keep the resulting commit with the outcome. Preserve the original
[run record](numerical-assets.md) with the revision actually built, relevant
local changes, dependency versions, executable and inputs. A moving branch
or later merge cannot identify an earlier result. Keep details there and link
from the finding. No duplicate register or update for an unchanged lookup.

## Integrate a tested change

Follow the project's review and test requirements. Check the intended behavior,
regressions and applicable numerical controls. Review all outgoing commits
and the diff, including pre-existing local commits. Commit only the intended
changes. Keep unrelated work and private research out. If required checks fail
or remain open, retain the task branch and explain what remains.

Where a request or standing agreement covers integration, recheck the clean
target checkout and relevant tips. If the base moved, revisit the choice and
test the combined tree. Merge the validated change into the agreed branch,
fast-forwarding where possible. Verify the integrated tree and rerun affected
checks if it differs from what passed.

A standing agreement can cover a normal push to the researcher's own fork
for a particular project. Apply it only within that scope. Verify a single
non-mirror destination and push only the agreed branch with an explicit
refspec. Compare the live remote SHA with the integrated commit before
reporting success. On rejection, inspect the divergence. Never force-push.
A fork push grants no authority for upstream writes, PRs, unrelated projects,
research backup or cleanup. Without publication authority, keep work local.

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
