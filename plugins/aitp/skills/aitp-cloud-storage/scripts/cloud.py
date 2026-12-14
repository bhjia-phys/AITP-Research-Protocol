#!/usr/bin/env python3
"""Inspect a thin checkout, seal a portable backup, or restore verified bytes.

No credentials, network calls, deletion of originals, or in-place updates.
Paths in the checkout and the archive are workspace-relative with forward slashes.
"""
import argparse
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tarfile
import tempfile
from contextlib import nullcontext

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'aitp-memory' / 'scripts'))
from cloud_catalog import catalog, digest, manifest_at, read_manifest, relative, unique

BLOCK = 1024 * 1024


def checksum(src, dst=None):
    h = hashlib.sha256()
    for chunk in iter(lambda: src.read(BLOCK), b''):
        h.update(chunk)
        if dst:
            dst.write(chunk)
    return h.hexdigest()


def sha(path):
    with path.open('rb') as src:
        return checksum(src)


def checked(path, want):
    if not digest(want) or sha(path) != want.lower():
        raise ValueError("missing or mismatched SHA-256: " + path.name)


def safe_path(root, name, transfer=False):
    target = root
    for component in relative(name).split('/'):
        lower = component.lower()
        if lower == '.git' or (transfer and (
                lower in {'.ssh', '.aws', '.gnupg', '.venv', '__pycache__', 'node_modules',
                          'credentials.json', 'token.json', 'id_rsa', 'id_ed25519', 'auth.json'}
                or lower.startswith('.env') or lower.endswith(('.pem', '.key', '.p12')))):
            raise ValueError("excluded from transfer: " + name)
        target = target / component
        try:
            info = target.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400
                or not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode))):
            raise ValueError("link or special file: " + name)
    return target


def select(names, paths):
    selected = set()
    for prefix in paths:
        relative(prefix)
        hits = {k for k in names if k == prefix or k.startswith(prefix + '/')}
        if not hits:
            raise ValueError("no match: " + prefix)
        selected.update(hits)
    return sorted(selected if paths else names)


def local_state(path, row, compare):
    if not path.exists():
        return 'absent'
    if not path.is_file():
        return 'conflict'
    if not compare:
        return 'present'
    if not digest(row.get('sha256')):
        return 'no-digest'
    return 'matched' if sha(path) == row['sha256'].lower() else 'conflict'


def provider_check(metadata, data, files, selected, full):
    """Compare supplied provider responses without treating members as downloaded."""
    with metadata.open(encoding='utf-8-sig') as stream:
        records = json.load(stream, object_pairs_hook=unique)
    observed = {}
    for row in records if isinstance(records, list) else [records]:
        if not isinstance(row, dict) or not isinstance(row.get('id'), str) or not row['id']:
            raise ValueError("expected provider metadata with an object ID")
        if row['id'] in observed:
            raise ValueError("duplicate provider ID")
        observed[row['id']] = row

    objects = {}
    issues = []
    for name in selected:
        state, entry = files[name]
        if state != 'declared':
            continue
        for kind, spec in [('file', entry),
                           ('slice', data.get('role_slices', {}).get(entry.get('role_slice'), {})),
                           ('bundle', data.get('bundles', {}).get(entry.get('bundle'), {}))]:
            key = spec.get('drive_id')
            if not key or (kind == 'slice' and name not in spec.get('paths', [])):
                continue
            want = (spec.get('sha256'), spec.get('size_bytes'))
            if key in objects and objects[key][1] != want:
                raise ValueError("inconsistent metadata for one object")
            objects[key] = (kind, want, name if kind == 'file' else entry['role_slice' if kind == 'slice' else 'bundle'])
    # A bootstrap archive may have no per-file rows (e.g. a second volume).
    unindexed = []
    if full:
        for kind, group in [('slice', 'role_slices'), ('bundle', 'bundles')]:
            for label, spec in data.get(group, {}).items():
                key = spec.get('drive_id')
                if key and key not in objects:
                    objects[key] = (kind, (spec.get('sha256'), spec.get('size_bytes')), label)
                    unindexed.append(label)
    counts = Counter()
    for key, (kind, (sha256, size), label) in objects.items():
        if key not in observed:
            counts['not_checked'] += 1
            continue
        row = observed[key]
        value = row.get('sha256Checksum', row.get('sha256_checksum'))
        if not digest(value) or not digest(sha256) or size is None or row.get('size') is None:
            problem = 'incomplete'
        elif (value.lower() != sha256.lower() or str(row['size']) != str(size)
              or row.get('trashed') is True):
            problem = 'mismatch'
        else:
            counts[kind + '_matched'] += 1
            continue
        counts[problem] += 1
        issues.append(dict(kind=kind, source=label, problem=problem))
    if not objects.keys() & observed.keys():
        raise ValueError("no matching provider IDs in this selection")
    return dict(objects=len(objects), counts=dict(counts), issues=issues, unindexed=unindexed,
                unrelated=len(observed.keys() - objects.keys()))


def inspect(root, args):
    mf = manifest_at(root)
    if mf is None:
        raise ValueError("no workspace manifest; backup and restore work without one")
    data = read_manifest(mf)
    files = catalog(data)
    selected = select(files, args.paths)
    provider = provider_check(args.metadata, data, files, selected, not args.paths) if args.metadata else None
    rows = []
    for name in selected:
        remote, meta = files[name]
        state = local_state(safe_path(root, name), meta, args.hash_local)
        rows.append(dict(path=name, local=state, declaration=remote,
                         sha256=meta.get('sha256'), role_slice=meta.get('role_slice'),
                         bundle=meta.get('bundle'), bytes=meta.get('size_bytes')))
    return dict(operation='status', manifest=mf.name, manifest_sha256=sha(mf),
                remote_checked=False, supplied_metadata=provider,
                local=dict(Counter(r['local'] for r in rows)),
                declarations=dict(Counter(r['declaration'] for r in rows)),
                files=rows if not args.summary else len(rows))


# Routing is a review suggestion. No file is staged or uploaded.
SMALL_TEXT = set(('.md .tex .bib .sty .bst .cls .py .jl .cpp .cc .c .h .hpp .f90 '
                  '.toml .yaml .yml .json .csv .tsv .srt .sh .sbatch').split())
ARTIFACTS = set(('.pdf .mp4 .png .jpg .zip .tar .gz .h5 .hdf5 .npz .npy '
                 '.dat .wfc .chk .cube .bin').split())
REVIEW_LIMIT = 500000


def classify(name, size, entry=None):
    path = Path(name.lower())
    if (any(p in {'build', 'builds', 'tmp', 'venv', '.scratch', '.pytest_cache'}
            or p.startswith('.env') or any(s in p for s in ('secret', 'credential', 'token'))
            for p in path.parts) or path.suffix in {'.pem', '.key', '.aux', '.log', '.tmp', '.pyc'}):
        return 'exclude'
    if 'development' in path.parts or '.worktrees' in path.parts:
        return 'external-repo'
    if entry:
        return 'drive-review' if entry[0] == 'declared' else 'hold-' + entry[0]
    if path.suffix in ARTIFACTS:
        return 'drive-review'
    if size <= REVIEW_LIMIT and (path.suffix in SMALL_TEXT or path.name in {'input', 'stru', 'kpt', 'makefile'}):
        return 'git-review'
    return 'manual-review'


def changed_paths(root):
    def names(*args):
        raw = subprocess.check_output(['git', '--no-optional-locks', '-C', str(root), *args])
        return set(raw.decode('utf8').split('\0')) - {''}

    # Check both layers. A staged edit can be hidden by a later worktree edit.
    diff = ('diff', '--no-ext-diff', '--no-textconv', '--name-only', '--no-renames', '-z')
    return (names(*diff, '--cached', '--') | names(*diff, '--')
            | names('ls-files', '--others', '--exclude-standard', '-z'))


def preview(root, source, paths):
    if source and not paths:
        raise ValueError('--source requires explicit workspace-relative file names')
    local = source.resolve(strict=True) if source else root
    if not local.is_dir():
        raise ValueError('expected a source directory')
    checkout = (root / '.git').exists()
    if not checkout and not paths:
        raise ValueError('outside a Git root, specify the files to review')
    dirty = changed_paths(root) if checkout else set()
    entries = catalog(read_manifest(manifest_at(root)))
    rows = []
    for name in sorted(set(paths) if paths else dirty):
        relative(name)
        row = dict(path=name)
        rows.append(row)
        try:
            path = safe_path(local, name, True)
            dest = safe_path(root, name, True)
        except ValueError:
            row['route'] = 'exclude'
            continue
        if any((parent / '.git').exists() for target, base in ((path, local), (dest, root))
               for parent in target.parents if base in parent.parents):
            row['route'] = 'external-repo'
            continue
        if not path.is_file():
            row['route'] = 'missing-or-directory'
            continue
        size = path.stat().st_size
        row.update(bytes=size, route=classify(name, size, entries.get(name)))
        if source and row['route'] not in {'exclude', 'external-repo'}:
            if name in dirty or (dest.exists() and not dest.is_file()):
                row['comparison'] = 'checkout-has-changes'
            elif not dest.exists():
                row['comparison'] = 'only-in-source'
            elif max(size, dest.stat().st_size) <= REVIEW_LIMIT:
                row['comparison'] = 'same' if sha(path) == sha(dest) else 'different-review-both'
            else:
                row['comparison'] = 'not-compared'
    return dict(preview_only=True, remote_checked=False,
                scope='explicit paths' if paths else 'Git changes only, ignored files omitted',
                totals=dict(Counter(row['route'] for row in rows)), files=rows)


def no_alias(names):
    seen = set()
    for name in names:
        folded = relative(name).casefold()
        if folded in seen:
            raise ValueError("duplicate or case collision: " + name)
        seen.add(folded)
    for name in seen:
        if any('/'.join(name.split('/')[:i]) in seen for i in range(1, name.count('/') + 1)):
            raise ValueError("file/directory collision: " + name)


def gather(root, paths):
    entries = {}

    def add(name):
        f = safe_path(root, name, True)
        if f.is_dir():
            for child in sorted(f.iterdir()):
                add(name + '/' + child.name)
        elif f.is_file():
            entries[name] = dict(size_bytes=f.stat().st_size, sha256=sha(f))
        else:
            raise ValueError("missing input: " + name)
    for name in paths:
        add(name)
    if not entries:
        raise ValueError("empty selection")
    no_alias(entries)
    return entries


def archive_info(name, size):
    entry = tarfile.TarInfo(name)
    entry.size = size
    entry.mode = 0o600
    return entry


def create_once(source, target):
    # Windows rename rejects an existing target, POSIX rename overwrites it.
    if os.name == 'nt':
        os.rename(source, target)
    else:
        os.link(source, target)


def revision(root):
    """Only bind the selected workspace, never an unrelated parent checkout."""
    if not (root / '.git').exists():
        return None

    def git(*args):
        proc = subprocess.run(['git', '--no-optional-locks', '-C', str(root), *args],
                              capture_output=True, text=True, encoding='utf-8', errors='replace')
        if proc.returncode:
            raise ValueError("cannot confirm Git revision at " + str(root))
        return proc.stdout.strip()
    return dict(commit=git('rev-parse', '--verify', 'HEAD'), branch=git('branch', '--show-current'))


def backup(root, args):
    store = args.store.resolve()
    if store == root or root in store.parents:
        raise ValueError("use a backup store outside the checkout")
    source = revision(root)
    files = gather(root, args.paths)
    result = dict(operation='backup', files=files, revision=source, applied=False, remote_checked=False,
                  bytes=sum(r['size_bytes'] for r in files.values()))
    if not args.apply:
        return result
    store.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=store) as tmp:
        archive = Path(tmp) / 'staging.tar'
        data = json.dumps(dict(files=files, revision=source), sort_keys=True, separators=(',', ':')).encode()
        if len(data) > 64 * 1024 * 1024:
            raise ValueError("index too large, split the selection")
        with tarfile.open(archive, 'w') as tf:
            tf.addfile(archive_info('AITP.json', len(data)), io.BytesIO(data))
            for name, row in sorted(files.items()):
                with safe_path(root, name, True).open('rb') as f:
                    tf.addfile(archive_info('files/' + name, row['size_bytes']), f)
        with tarfile.open(archive, 'r:') as tf:
            check_members(tf, files, 'files/', None)
        if gather(root, args.paths) != files or revision(root) != source:
            raise ValueError("source changed during backup, retry on a stable selection")
        key = sha(archive)
        dest = store / (key + '.tar')
        try:
            create_once(archive, dest)
        except FileExistsError:
            if dest.is_symlink() or not dest.is_file():
                raise ValueError("unsafe backup destination")
            result['reused'] = True
        checked(dest, key)
        result.update(applied=True, archive=str(dest), sha256=key)
    return result


def check_members(tf, files, prefix, stage, allow_other=False):
    """Stream only declared regular members. Never extract archive paths directly."""
    pending = {prefix + n: n for n in files}
    found = set()
    for member in tf:
        key = member.name
        if key == 'AITP.json' and not allow_other:
            continue
        if key.startswith('./'):
            key = key[2:]
        if key not in pending:
            if allow_other:
                continue
            raise ValueError("unexpected backup member: " + key)
        name = pending[key]
        if not member.isfile() or name in found:
            raise ValueError("invalid or duplicate member: " + name)
        found.add(name)
        row = files[name]
        if member.size != row.get('size_bytes') or not digest(row.get('sha256')):
            raise ValueError("missing or mismatched member metadata: " + name)
        dest = (stage / name) if stage else None
        if dest:
            dest.parent.mkdir(parents=True, exist_ok=True)
        with tf.extractfile(member) as src, (dest.open('xb') if dest else nullcontext()) as dst:
            if checksum(src, dst) != row['sha256'].lower():
                raise ValueError("member SHA-256 mismatch: " + name)
    if found != set(files):
        raise ValueError("missing members: " + ', '.join(sorted(set(files) - found)))


def read_index(tf):
    first = tf.next()
    if not first or first.name != 'AITP.json' or not first.isfile() or first.size > 64 * 1024 * 1024:
        raise ValueError("missing or invalid AITP backup index")
    with tf.extractfile(first) as f:
        data = json.load(f, object_pairs_hook=unique)
    files = data.get('files') if isinstance(data, dict) else None
    if not isinstance(files, dict) or not files or any(not isinstance(r, dict) for r in files.values()):
        raise ValueError("invalid backup index")
    no_alias(files)
    return files, data.get('revision')


def publish(root, files, stage):
    states = {k: local_state(safe_path(root, k, True), v, True) for k, v in files.items()}
    clashes = [k for k, state in states.items() if state not in ('absent', 'matched')]
    if clashes:
        raise ValueError("existing local changes, restore to an empty checkout: " + ', '.join(clashes))
    for name, state in states.items():
        if state == 'absent' and stage:
            path = safe_path(root, name, True)
            path.parent.mkdir(parents=True, exist_ok=True)
            create_once(stage / name, path)
            checked(path, files[name]['sha256'])
            states[name] = 'restored'
    return states


def restore(root, args):
    apply = getattr(args, 'apply', False)
    checked(args.archive, args.sha256)
    with tarfile.open(args.archive, 'r:') as tf:
        files, source = read_index(tf)
        if args.expect_commit and (not source or args.expect_commit != source['commit']):
            raise ValueError("archive does not match the requested Git commit")
        target = revision(root) if args.command == 'restore' else None
        if target and target != source:
            raise ValueError("Git revision or branch differs, restore into an empty directory for comparison")
        chosen = {n: files[n] for n in select(files, args.paths)}
        with tempfile.TemporaryDirectory(dir=root) if apply else nullcontext() as tmp:
            stage = Path(tmp) if tmp else None
            check_members(tf, chosen, 'files/', stage, allow_other=bool(args.paths))
            if args.command == 'verify':
                return dict(operation='verify', verified=len(chosen), sha256=args.sha256, revision=source)
            if revision(root) != target:
                raise ValueError("destination Git revision changed during restore")
            return dict(operation='restore', applied=apply, revision=source,
                        checkout_matched=bool(target), files=publish(root, chosen, stage))


def recover(root, args):
    """Restore existing direct downloads or selected members of a Drive manifest."""
    mf = manifest_at(root)
    if mf is None:
        raise ValueError("recover requires a manifest, use restore for an AITP archive")
    data = read_manifest(mf)
    files = catalog(data)
    selected = select(files, args.paths)
    kind = 'role_slice' if args.slice else 'bundle' if args.bundle else None
    group = args.slice or args.bundle
    entries = {}
    for name in selected:
        state, row = files[name]
        if state != 'declared' or not digest(row.get('sha256')):
            raise ValueError("no usable declaration or checksum: " + name)
        if kind and row.get(kind) != group:
            raise ValueError("wrong source group for " + name)
        safe_path(root, name, True)
        entries[name] = row
    no_alias(entries)
    if kind:
        container = data[kind + 's'][group]
        checked(args.source, container.get('sha256'))
        base = container.get('extract_to', '.')
        if base != '.':
            base = relative(base)
    else:
        if len(entries) != 1:
            raise ValueError("direct download requires exactly one file")
        checked(args.source, entries[selected[0]]['sha256'])
    with tempfile.TemporaryDirectory(dir=root) if args.apply else nullcontext() as tmp:
        stage = Path(tmp) if tmp else None
        if kind:
            members = {}
            for name, row in entries.items():
                if base != '.' and not name.startswith(base + '/'):
                    raise ValueError("member outside extraction base")
                members[name if base == '.' else name[len(base)+1:]] = row
            with tarfile.open(args.source, 'r:*') as tf:
                check_members(tf, members, '', stage / base if stage else None, allow_other=True)
        elif stage:
            target = stage / selected[0]
            target.parent.mkdir(parents=True, exist_ok=True)
            with args.source.open('rb') as src, target.open('xb') as dest:
                if checksum(src, dest) != entries[selected[0]]['sha256'].lower():
                    raise ValueError("source changed during recovery")
        return dict(operation='recover', applied=args.apply, files=publish(root, entries, stage))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True, help='existing workspace directory')
    sub = parser.add_subparsers(dest='command', required=True)
    plan = sub.add_parser('checkpoint', help='preview changes or compare named files without publishing')
    plan.add_argument('--source', type=Path, help='another workspace root, requires explicit files')
    plan.add_argument('paths', nargs='*')
    for command in ('status', 'backup', 'verify', 'restore', 'recover'):
        op = sub.add_parser(command)
        op.add_argument('paths', nargs='+' if command in ('backup', 'recover') else '*')
        if command in ('backup', 'restore', 'recover'):
            op.add_argument('--apply', action='store_true', help='write after verification')
        if command == 'status':
            op.add_argument('--hash-local', action='store_true')
            op.add_argument('--metadata', type=Path, help='compare supplied provider object metadata')
            op.add_argument('--summary', action='store_true')
        elif command == 'backup':
            op.add_argument('--store', type=Path, required=True, help='outside checkout')
        elif command == 'recover':
            op.add_argument('--source', type=Path, required=True)
            sources = op.add_mutually_exclusive_group()
            sources.add_argument('--slice')
            sources.add_argument('--bundle')
        else:
            op.add_argument('--archive', type=Path, required=True)
            op.add_argument('--sha256', required=True)
            op.add_argument('--expect-commit', help='require the exact source commit, even outside Git')
    args = parser.parse_args(argv)
    root = args.root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("expected a workspace directory")
    action = dict(status=inspect, backup=backup, verify=restore, restore=restore, recover=recover)
    if args.command == 'checkpoint':
        result = preview(root, args.source, args.paths)
    else:
        result = action[args.command](root, args)
    print(json.dumps(result, sort_keys=True, indent=2))
    if (result.get('supplied_metadata') or {}).get('issues'):
        raise SystemExit(1)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, EOFError, tarfile.TarError, subprocess.CalledProcessError) as exc:
        sys.exit('AITP storage: ' + str(exc))
