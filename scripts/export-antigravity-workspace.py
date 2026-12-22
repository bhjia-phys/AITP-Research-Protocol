#!/usr/bin/env python3
"""Export shared Codex Cloud and Antigravity Remote instructions to a new directory."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

SOURCE = Path(__file__).resolve().parents[1]
PLUGIN = SOURCE / 'plugins' / 'aitp'
SKILLS = {'aitp-initial', 'aitp-memory', 'aitp-cloud-storage', 'aitp-verify', 'aitp-writing',
          'aitp-research', 'aitp-distill', 'aitp-improve', 'aitp-human-learning',
          'aitp-human-brainstorming', 'aitp-notebooklm', 'aitp-translate'}


def remote_text(name, text):
    # Keep review prompts as references instead of registering desktop agents.
    text = text.replace('../agents/aitp-', '../aitp-reviews/aitp-')
    # Only remove paragraphs that require desktop-specific model adapters.
    if name == 'skills/aitp-memory/SKILL.md':
        text = re.sub(r'(?ms)^For cross-model collaboration .*?^session\.\n\n', '', text)
    if name == 'skills/aitp-verify/SKILL.md':
        text = re.sub(r'(?ms)^On Gemini hosts with the local OpenAI Codex CLI.*?when independence is required\.\n', '', text)
    if name == 'skills/aitp-human-learning/SKILL.md':
        text = re.sub(r'(?m)^\| A GPT explanation .*aitp-gemini-collaboration.*\n', '', text)
    if name.endswith('/references/research-teams.md'):
        text = re.sub(r'(?s)On Gemini hosts with the local Codex CLI.*?implementation and benchmark scripts\)\. ', '', text)
    if name.endswith('/references/process-review.md'):
        text = text.replace('**Google Antigravity:**', '**Google Antigravity desktop with a local transcript:**')
    if name.startswith('aitp-reviews/'):
        text = re.sub(r'(?s)^---\n.*?\n---\n+', '', text)
    if re.search(r'aitp-(gemini|codex)-collaboration/SKILL\.md', text):
        raise ValueError('unresolved desktop adapter in ' + name)
    return text.rstrip('\n') + '\n'


def collect():
    files = {'assets/placement-rules.json': PLUGIN / 'assets/placement-rules.json',
             'aitp-reviews/aitp-reader.md': PLUGIN / 'agents/aitp-reader.md',
             'aitp-reviews/aitp-reviewer.md': PLUGIN / 'agents/aitp-reviewer.md',
             'aitp-LICENSE.txt': SOURCE / 'LICENSE'}
    tracked = subprocess.check_output(['git', 'ls-files', '-z', '--', 'plugins/aitp/skills'],
                                      cwd=SOURCE).decode().split('\0')
    paths = {SOURCE / x for x in tracked if x}
    for path in sorted(paths):
        rel = path.relative_to(PLUGIN)
        if rel.parts[1] in SKILLS and path.suffix in {'.md', '.py', '.bst', '.tex', '.sty'}:
            files[rel.as_posix()] = path
    result = {}
    for name, path in files.items():
        if path.is_symlink() or SOURCE not in path.resolve().parents:
            raise ValueError('invalid export source ' + name)
        body = path.read_text(encoding='utf8')
        if name.endswith('.md'):
            body = remote_text(name, body)
        result[name] = body.encode('utf8')
    if any('skills/' + skill + '/SKILL.md' not in result for skill in SKILLS):
        raise ValueError('incomplete skill set')
    for required in ('aitp-cloud-storage/scripts/cloud.py', 'aitp-memory/scripts/cloud_catalog.py',
                     'aitp-memory/references/antigravity-remote.md',
                     'aitp-memory/references/workspace-modes.md'):
        if 'skills/' + required not in result:
            raise ValueError('missing tracked resource ' + required)
    return result


def export(destination):
    files = collect()
    meta = dict(source='bhjia-phys/AITP-Research-Protocol',
                base=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=SOURCE, text=True).strip(),
                profile='antigravity-remote', skills=sorted(SKILLS),
                # Keep the profile name for existing consumers.
                hosts=['codex-cloud', 'antigravity-remote'],
                version=json.loads((PLUGIN / 'plugin.json').read_text(encoding='utf8'))['version'].split('+')[0],
                sha256={k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())})
    destination.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        f = destination / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
    (destination / 'aitp-export.json').write_bytes((json.dumps(meta, indent=2) + '\n').encode('utf8'))
    print(f'{len(SKILLS)} repository skills, {len(files)} files in {destination}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path, help='new directory to stage the contents of .agents/')
    export(parser.parse_args().destination)
