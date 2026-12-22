#!/usr/bin/env python3
"""Unit tests for scripts/install-antigravity.py."""
import importlib.util
import json
import os
import tempfile
import unittest

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
INSTALLER_PATH = os.path.join(SCRIPTS_DIR, "install-antigravity.py")

spec = importlib.util.spec_from_file_location("install_antigravity", INSTALLER_PATH)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallAntigravityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dest = os.path.join(self.tmp.name, "aitp")

    def tearDown(self):
        self.tmp.cleanup()

    def test_default_install_filters_gemini_collab_and_adapts_agents_and_hooks(self):
        installer.install(self.dest, python_cmd="python", no_hooks=False)

        skills_dir = os.path.join(self.dest, "skills")
        self.assertTrue(os.path.isfile(os.path.join(skills_dir, "aitp-codex-collaboration", "SKILL.md")))
        self.assertTrue(os.path.isfile(os.path.join(skills_dir, "aitp-cloud-storage", "SKILL.md")))
        self.assertFalse(os.path.exists(os.path.join(skills_dir, "aitp-gemini-collaboration")))
        self.assertFalse(os.path.exists(os.path.join(self.dest, "hooks", "hooks.json")))

        for rel in ("README.md", "skills/aitp-memory/SKILL.md", "skills/aitp-human-learning/SKILL.md"):
            with open(os.path.join(self.dest, rel), encoding="utf-8") as fh:
                self.assertNotIn("aitp-gemini-collaboration/SKILL.md", fh.read())
        for rel in ("aitp-memory/scripts/cloud_catalog.py", "aitp-cloud-storage/scripts/cloud.py",
                    "aitp-translate/scripts/check_translation.py"):
            self.assertTrue(os.path.isfile(os.path.join(skills_dir, rel)))

        # hooks.json should rewrite python3 -> python.
        hooks_path = os.path.join(self.dest, "hooks.json")
        self.assertTrue(os.path.isfile(hooks_path))
        with open(hooks_path, encoding="utf-8") as fh:
            hooks = json.load(fh)
        cmd = hooks["aitp-session-start"]["SessionStart"][0]["command"]
        self.assertTrue(cmd.startswith("python "))

        # Agents should have Antigravity native read-only frontmatter.
        for agent_name in ("aitp-reader.md", "aitp-reviewer.md"):
            with open(os.path.join(self.dest, "agents", agent_name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("subagent: true\n", text)
            self.assertIn("mainAgent: false\n", text)
            self.assertIn("tools: [read_file, run_command, manage_task]\n", text)

    def test_maintained_plugins_share_release_and_librpa_guides(self):
        installer.install(self.dest, python_cmd="python")
        versions = []
        for host, root, manifest in (
            ("codex", installer.SOURCE_PLUGIN, ".codex-plugin/plugin.json"),
            ("antigravity", self.dest, "plugin.json"),
        ):
            with self.subTest(host=host):
                with open(os.path.join(root, manifest), encoding="utf-8") as fh:
                    data = json.load(fh)
                self.assertEqual(data["name"], "aitp")
                version, _, build = data["version"].partition("+")
                self.assertTrue(build.startswith(host + "."))
                versions.append(version)
                method = os.path.join(root, "skills", "aitp-research", "methods",
                                      "librpa", "developing-librpa")
                with open(os.path.join(method, "SKILL.md"), encoding="utf-8") as fh:
                    entry = fh.read()
                for guide in ("oml-workflow.md", "materials-database.md"):
                    self.assertIn("references/" + guide, entry)
                    self.assertTrue(os.path.isfile(os.path.join(method, "references", guide)))
                memory = os.path.join(root, "skills", "aitp-memory")
                with open(os.path.join(memory, "SKILL.md"), encoding="utf-8") as fh:
                    entry = fh.read()
                self.assertIn("references/workspace-modes.md", entry)
                for skill in ("aitp-improve", "aitp-initial"):
                    link = f"../{skill}/SKILL.md"
                    self.assertIn(link, entry)
                    self.assertTrue(os.path.isfile(os.path.join(memory, link)))
                learning = os.path.join(root, "skills", "aitp-human-learning")
                with open(os.path.join(learning, "SKILL.md"), encoding="utf-8") as fh:
                    learning_text = fh.read()
                for rel_skill in ("../aitp-notebooklm/SKILL.md", "../aitp-translate/SKILL.md"):
                    self.assertIn(rel_skill, learning_text)
                    self.assertTrue(os.path.isfile(os.path.join(learning, rel_skill)))
                initial = os.path.join(root, "skills", "aitp-initial")
                setup = "references/obsidian-codex.md"
                with open(os.path.join(initial, "SKILL.md"), encoding="utf-8") as fh:
                    self.assertIn(f"]({setup})", fh.read())
                self.assertTrue(os.path.isfile(os.path.join(initial, setup)))
                with open(os.path.join(root, "hooks", "session-start.txt"), encoding="utf-8") as fh:
                    self.assertNotIn("aitp-initial", fh.read())
                guide = os.path.join(memory, "references", "workspace-modes.md")
                with open(guide, encoding="utf-8") as fh:
                    modes = fh.read()
                for mode in ("Local", "Hybrid", "Cloud"):
                    self.assertIn("| **" + mode + "** |", modes)
        self.assertEqual(versions[0], versions[1])

    def test_include_gemini_collaboration_flag_keeps_both(self):
        installer.install(
            self.dest,
            python_cmd="python3",
            no_hooks=False,
            include_gemini_collaboration=True,
        )
        skills_dir = os.path.join(self.dest, "skills")
        self.assertTrue(os.path.isfile(os.path.join(skills_dir, "aitp-codex-collaboration", "SKILL.md")))
        self.assertTrue(os.path.isfile(os.path.join(skills_dir, "aitp-gemini-collaboration", "SKILL.md")))

    def test_no_hooks_omits_hooks_json(self):
        installer.install(self.dest, python_cmd="python", no_hooks=True)
        self.assertFalse(os.path.exists(os.path.join(self.dest, "hooks.json")))


if __name__ == "__main__":
    unittest.main()
