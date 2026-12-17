#!/usr/bin/env python3
"""Compare explicit local source checkouts of one project. No remote queries or cleanup."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


def local_environment():
    # Do not let a caller's repository override the selected checkout.
    env = os.environ.copy()
    for key in ("GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        env.pop(key, None)
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    return env


def git(path, *args):
    result = subprocess.run(
        ["git", "-C", str(path), "-c", "core.fsmonitor=false", *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=local_environment())
    # Warnings about inaccessible files or missing object stores matter here.
    if result.returncode or result.stderr:
        raise ValueError("git " + args[0] + " reported an error or warning")
    return os.fsdecode(result.stdout)


def registrations(text):
    """Git porcelain -z preserves spaces and newlines in paths."""
    for record in text.split("\0\0"):
        if not record:
            continue
        fields = {}
        for field in record.split("\0"):
            key, _, value = field.partition(" ")
            fields[key] = value
        branch = fields.get("branch", "")
        yield dict(path=fields["worktree"], head=fields.get("HEAD"),
                   branch=branch[len("refs/heads/"):] if branch else None,
                   flags=[k for k in ("detached", "bare", "locked", "prunable") if k in fields])


def inspect(paths, branch=None):
    stores, checked, errors = {}, {}, []
    for raw in paths:
        path = Path(raw)
        try:
            path = path.resolve(strict=True)
            if path in checked:
                continue
            top = git(path, "rev-parse", "--show-toplevel").rstrip("\n")
            if Path(top).resolve() != path:
                raise ValueError("specify the checkout root, not a subdirectory")
            common = (path / git(path, "rev-parse", "--git-common-dir").rstrip("\n")).resolve()
            if common not in stores:
                heads = dict(line.split("\t", 1) for line in git(
                    path, "for-each-ref", "--format=%(refname:strip=2)%09%(objectname)",
                    "refs/heads/").splitlines())
                trees = list(registrations(git(path, "worktree", "list", "--porcelain", "-z")))
                stores[common] = dict(common_dir=str(common), worktrees=trees,
                                      branch_count=len(heads), branches={
                                          n: h for n, h in heads.items() if branch is None or n == branch})
            if not any(Path(w["path"]) == path for w in stores[common]["worktrees"]):
                raise ValueError("root disagrees with worktree registration")
            # Never follow another registration to inspect its files without a named path.
            checked[path] = "unknown"
            status = git(path, "status", "--porcelain=v1", "-z", "--untracked-files=normal",
                         "--ignore-submodules=none")
            checked[path] = "changes" if status else "clean"
        except (OSError, ValueError, RuntimeError, KeyError) as exc:
            errors.append(dict(path=str(path), issue=str(exc)))

    tips = {}
    for store in stores.values():
        for tree in store["worktrees"]:
            tree["status"] = checked.get(Path(tree["path"]), "not inspected")
        for name, sha in store["branches"].items():
            tips.setdefault(name, set()).add(sha)
    return dict(repositories=list(stores.values()), errors=errors,
                different_tips=sorted(n for n, values in tips.items() if len(values) > 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+", help="trusted local checkout roots for one project")
    parser.add_argument("--branch", help="limit the branch comparison to this exact name")
    args = parser.parse_args()
    report = inspect(args.roots, args.branch)
    print(json.dumps(report, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
