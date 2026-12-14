"""Interpret workspace storage declarations. No network access or file mutations."""
import json
import os
from pathlib import Path, PureWindowsPath
import re


def relative(name):
    """Accept paths shared by Git, Windows, POSIX and tar archives."""
    if not isinstance(name, str) or not name or '\\' in name or ':' in name or '\0' in name:
        raise ValueError("invalid workspace-relative path")
    for part in name.split('/'):
        if (not part or part in ('.', '..') or part.endswith((' ', '.'))
                or PureWindowsPath(part).is_reserved()):
            raise ValueError("unsafe workspace-relative path: " + name)
    return name


def digest(value):
    return isinstance(value, str) and bool(re.fullmatch('[a-fA-F0-9]{64}', value))


def unique(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError("duplicate manifest key: " + k)
        obj[k] = v
    return obj


def manifest_at(root):
    options = [Path(root) / rel for rel in ('drive-manifest.json', '.aitp/cloud-manifest.json')]
    return next((f for f in options if f.is_file()), None)


def read_manifest(path):
    if path is None:
        return {}
    with open(path, encoding='utf-8-sig') as fh:
        obj = json.load(fh, object_pairs_hook=unique)
    if not isinstance(obj, dict):
        raise ValueError("expected a manifest object")
    return obj


def located(row):
    return any(isinstance(row.get(k), str) and row[k].strip()
               for k in ('drive_id', 'remote_path', 'drive_url', 'uri'))


def catalog(data):
    """Return path -> (availability, metadata). Explicit file rows outrank lists."""
    result = {}
    for key in ('bundles', 'role_slices'):
        if not isinstance(data.get(key, {}), dict) or any(
                not isinstance(group, dict) for group in data.get(key, {}).values()):
            raise ValueError("expected an object: " + key)
    legacy = data.get('drive_backed_paths', [])
    if not isinstance(legacy, list):
        raise ValueError("drive_backed_paths must be a list")
    for path in legacy:
        result[relative(path)] = ('legacy', {})
    slices = data.get('role_slices', {})
    for name, sl in slices.items():
        if not isinstance(sl, dict) or not isinstance(sl.get('paths', []), list):
            raise ValueError("invalid role slice: " + name)
        for path in sl.get('paths', []):
            result[relative(path)] = ('declared' if located(sl) else 'unknown', {'role_slice': name})
    files = data.get('files', {})
    if isinstance(files, dict):
        entries = files.items()
    elif isinstance(files, list):
        entries = ((None, v) for v in files)
    else:
        raise ValueError("expected files object or list")
    seen = set()
    for key, row in entries:
        if key is None and isinstance(row, str):
            result.setdefault(relative(row), ('legacy', {}))
            continue
        if not isinstance(row, dict):
            raise ValueError("invalid file entry")
        path = relative(row.get('path', row.get('aitp_path', key)))
        if path in seen or (row.get('aitp_path') is not None and row['aitp_path'] != path):
            raise ValueError("ambiguous file entry: " + path)
        seen.add(path)
        tier = row.get('tier_status', row.get('status'))
        if 'tier_status' in row and 'status' in row and row['status'] != tier:
            state = 'unknown'
        elif tier == 'local-archive-only':
            state = 'archive-only'
        elif tier not in (None, 'remote-only', 'remote-mirrored'):
            state = 'pending' if tier == 'pending' else 'unknown'
        else:
            sl = slices.get(row.get('role_slice'), {})
            bundle = data.get('bundles', {}).get(row.get('bundle'), {})
            reference = (located(row) or (located(sl) and path in sl.get('paths', []))
                         or (isinstance(bundle, dict) and located(bundle)))
            state = 'declared' if reference else 'unknown'
        result[path] = (state, row)
    return result


def link_states(path):
    base = Path(path).absolute().parent
    if base.name == '.aitp':
        base = base.parent
    return {os.path.normpath(base / name): state
            for name, (state, _) in catalog(read_manifest(path)).items()}
