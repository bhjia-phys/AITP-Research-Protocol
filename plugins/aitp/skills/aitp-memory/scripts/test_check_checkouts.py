"""Small, offline checkout selection controls for check_checkouts.py."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import check_checkouts as check


class Checkouts(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def repo(self, name):
        path = self.root / name
        path.mkdir()

        def git(*args):
            subprocess.run(["git", "-C", str(path), "-c", "user.name=Test",
                            "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
                            *args], check=True, stdout=subprocess.PIPE, env=check.local_environment())

        git("init", "-q")
        git("symbolic-ref", "HEAD", "refs/heads/main")
        (path / "file").write_text(name, encoding="utf8")
        git("add", "file")
        git("commit", "-qm", name)
        git("branch", "trial/a")
        return path

    def test_two_clones_one_branch_name_and_untracked_work(self):
        a, b = self.repo("first copy"), self.repo("second")
        (b / "notes").write_text("pending", encoding="utf8")
        index = (b / ".git/index").read_bytes()
        with patch.dict(os.environ, GIT_DIR=str(a / ".git"), GIT_INDEX_FILE=str(a / ".git/index")):
            report = check.inspect([a, a, b], "main")
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["different_tips"], ["main"])
        self.assertEqual([r["branch_count"] for r in report["repositories"]], [2, 2])
        self.assertEqual([r["worktrees"][0]["status"] for r in report["repositories"]],
                         ["clean", "changes"])
        self.assertEqual(index, (b / ".git/index").read_bytes())

    def test_staged_and_unstaged_files(self):
        a = self.repo("edits")
        (a / "file").write_text("first", encoding="utf8")
        self.assertEqual(check.inspect([a])["repositories"][0]["worktrees"][0]["status"], "changes")
        subprocess.run(["git", "-C", str(a), "add", "file"], check=True,
                       env=check.local_environment())
        self.assertEqual(check.inspect([a])["repositories"][0]["worktrees"][0]["status"], "changes")

    def test_shared_store_and_old_registration(self):
        a, b = self.root / "a", self.root / "b"
        a.mkdir()
        b.mkdir()

        def git(path, cmd, *args):
            if cmd == "rev-parse":
                return str(path if args[0] == "--show-toplevel" else a / ".git")
            if cmd == "for-each-ref":
                return "main\t123\n"
            if cmd == "worktree":
                return (f"worktree {a}\0HEAD 123\0branch refs/heads/main\0\0"
                        f"worktree {b}\0HEAD 456\0detached\0locked elsewhere\0\0"
                        "worktree /missing path\0HEAD 789\0detached\0prunable old\0\0")
            if cmd == "status":
                if path == b:
                    raise ValueError("unreadable")
                return ""
            self.fail(cmd)

        with patch.object(check, "git", git):
            report = check.inspect([a, b])
        self.assertEqual(len(report["repositories"]), 1)
        trees = report["repositories"][0]["worktrees"]
        self.assertEqual(trees[1]["flags"], ["detached", "locked"])
        self.assertEqual(trees[2]["flags"], ["detached", "prunable"])
        self.assertEqual([w["status"] for w in trees], ["clean", "unknown", "not inspected"])
        self.assertEqual(len(report["errors"]), 1)

    def test_reject_nested_folder_and_missing_checkout(self):
        root = self.repo("parent")
        folder = root / "experiment"
        folder.mkdir()
        report = check.inspect([folder, root / "missing"])
        self.assertEqual(report["repositories"], [])
        self.assertEqual(len(report["errors"]), 2)


if __name__ == "__main__":
    unittest.main()
