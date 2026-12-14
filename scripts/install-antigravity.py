#!/usr/bin/env python3
"""Install the AITP plugin into Google Antigravity (~/.gemini/config/plugins/aitp).

Copies the shared plugin bundle from plugins/aitp, adapts the two read-only
subagent frontmatters (aitp-reader.md, aitp-reviewer.md) to Antigravity's
native subagent schema without altering the source checkout, and configures
hooks.json for the local OS Python command. Standard library only.
"""
import argparse
import json
import os
import re
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_PLUGIN = os.path.join(REPO_ROOT, "plugins", "aitp")
DEFAULT_DEST = os.path.join(os.path.expanduser("~"), ".gemini", "config", "plugins", "aitp")

COPY_DIRS = ("skills", "assets", "examples", "hooks")
COPY_FILES = ("plugin.json", "hooks.json", "README.md")
DEFAULT_EXCLUDED_SKILLS = ("aitp-gemini-collaboration",)

# Mapping from Claude/Codex agent tool names used in plugins/aitp/agents/*.md
# to Antigravity native tool names (read-only + shell, never write/edit).
TOOL_MAP = {
    "Read": ["read_file"],
    "Glob": ["read_file"],
    "Grep": ["read_file"],
    "Bash": ["run_command", "manage_task"],
    "WebSearch": ["search_web"],
    "WebFetch": ["search_web"],
}


def adapt_agent_frontmatter(text):
    """Rewrite Claude-style agent frontmatter for Antigravity subagents."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return text
    fm_lines = match.group(1).splitlines()
    body = text[match.end():]

    out_lines = []
    tools = []
    for line in fm_lines:
        if line.startswith("tools:"):
            raw = line.split(":", 1)[1].strip()
            for item in re.split(r"[\s,\[\]]+", raw):
                item = item.strip()
                if not item:
                    continue
                for mapped in TOOL_MAP.get(item, []):
                    if mapped not in tools:
                        tools.append(mapped)
        elif line.startswith(("subagent:", "mainAgent:", "model:", "color:")):
            continue
        else:
            out_lines.append(line)

    if not tools:
        tools = ["read_file", "run_command", "manage_task"]

    out_lines.append("subagent: true")
    out_lines.append("mainAgent: false")
    out_lines.append("tools: [" + ", ".join(tools) + "]")
    return "---\n" + "\n".join(out_lines) + "\n---\n" + body


def adapt_hooks_json(path, python_cmd):
    """Set the local OS Python executable in the installed hooks.json."""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    for spec in data.values():
        if not isinstance(spec, dict):
            continue
        for event_handlers in spec.values():
            if not isinstance(event_handlers, list):
                continue
            for handler in event_handlers:
                if isinstance(handler, dict) and isinstance(handler.get("command"), str):
                    cmd = handler["command"]
                    if cmd.startswith(("python3 ", "python ")):
                        handler["command"] = python_cmd + " " + cmd.split(" ", 1)[1]
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=2)
        fh.write("\n")


def install(dest, python_cmd, no_hooks=False, include_gemini_collaboration=False):
    if not os.path.isfile(os.path.join(SOURCE_PLUGIN, "plugin.json")):
        raise SystemExit(f"Source plugin manifest not found under {SOURCE_PLUGIN}")

    os.makedirs(dest, exist_ok=True)

    for dirname in COPY_DIRS:
        src_dir = os.path.join(SOURCE_PLUGIN, dirname)
        dst_dir = os.path.join(dest, dirname)
        if os.path.isdir(dst_dir):
            shutil.rmtree(dst_dir)
        shutil.copytree(src_dir, dst_dir, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    if not include_gemini_collaboration:
        for skill_name in DEFAULT_EXCLUDED_SKILLS:
            excluded_dir = os.path.join(dest, "skills", skill_name)
            if os.path.isdir(excluded_dir):
                shutil.rmtree(excluded_dir)

    # Remove Claude/Codex hooks/hooks.json from the installed Antigravity copy.
    legacy_hooks = os.path.join(dest, "hooks", "hooks.json")
    if os.path.exists(legacy_hooks):
        os.remove(legacy_hooks)

    for filename in COPY_FILES:
        if no_hooks and filename == "hooks.json":
            dst_hooks = os.path.join(dest, "hooks.json")
            if os.path.exists(dst_hooks):
                os.remove(dst_hooks)
            continue
        shutil.copy2(os.path.join(SOURCE_PLUGIN, filename), os.path.join(dest, filename))

    if not include_gemini_collaboration:
        # A filtered bundle must not ask a learner to open a removed file.
        for rel in ("README.md", "skills/aitp-memory/SKILL.md", "skills/aitp-human-learning/SKILL.md"):
            path = os.path.join(dest, rel)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            text = re.sub(r"\[([^\]]+)\]\((?:\.\./|skills/)aitp-gemini-collaboration/SKILL\.md\)",
                          r"\1 (optional on other hosts, omitted here)", text)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)

    if not no_hooks:
        adapt_hooks_json(os.path.join(dest, "hooks.json"), python_cmd)

    # Adapt agents/*.md into Antigravity subagent frontmatter.
    src_agents = os.path.join(SOURCE_PLUGIN, "agents")
    dst_agents = os.path.join(dest, "agents")
    if os.path.isdir(dst_agents):
        shutil.rmtree(dst_agents)
    os.makedirs(dst_agents, exist_ok=True)
    installed_agents = []
    for name in sorted(os.listdir(src_agents)):
        if not name.endswith(".md"):
            continue
        src_path = os.path.join(src_agents, name)
        with open(src_path, encoding="utf-8") as fh:
            adapted = adapt_agent_frontmatter(fh.read())
        with open(os.path.join(dst_agents, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(adapted)
        installed_agents.append(name)

    # Print inventory summary.
    with open(os.path.join(dest, "plugin.json"), encoding="utf-8") as fh:
        manifest = json.load(fh)
    skills_root = os.path.join(dest, "skills")
    top_skills = sorted(
        d for d in os.listdir(skills_root)
        if os.path.isfile(os.path.join(skills_root, d, "SKILL.md"))
    )
    print(f"Installed AITP {manifest.get('version')} to {dest}")
    print(f"  Skills ({len(top_skills)} top-level): {', '.join(top_skills)}")
    print(f"  Agents ({len(installed_agents)}): {', '.join(installed_agents)}")
    print(f"  Hooks: {'disabled (--no-hooks)' if no_hooks else f'hooks.json ({python_cmd})'}")
    print("Start a new Antigravity turn or session to load the updated plugin.")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install the AITP plugin for Google Antigravity.")
    parser.add_argument(
        "--dest",
        default=DEFAULT_DEST,
        help=f"Target Antigravity plugin directory (default: {DEFAULT_DEST})",
    )
    parser.add_argument(
        "--python",
        dest="python_cmd",
        default="python" if os.name == "nt" else "python3",
        help="Python executable name to write into hooks.json (default: python on Windows, python3 on POSIX)",
    )
    parser.add_argument(
        "--no-hooks",
        action="store_true",
        help="Install skills and agents without hooks.json",
    )
    parser.add_argument(
        "--include-gemini-collaboration",
        action="store_true",
        help="Also install the Codex/Claude-host aitp-gemini-collaboration Skill",
    )
    args = parser.parse_args(argv)
    install(
        os.path.abspath(os.path.expanduser(args.dest)),
        args.python_cmd,
        no_hooks=args.no_hooks,
        include_gemini_collaboration=args.include_gemini_collaboration,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
