"""Offline CLI and transfer controls. Run directly with python -B test_cloud.py."""
import contextlib
import hashlib
import io
import json
import subprocess
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest import mock

import cloud


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.root = self.base / 'sender'
        self.receiver = self.base / 'receiver'
        self.receiver.mkdir()
        self.store = self.base / 'store'
        self.paths = ['demo/calculations/a/raw.h5', 'demo/calculations/b/raw.h5']
        for i, name in enumerate(self.paths):
            path = self.root / name
            path.parent.mkdir(parents=True)
            path.write_bytes(bytes([i, 255, 0, 10]))
        self.mf = self.receiver / 'drive-manifest.json'

    def call(self, *args, root=None):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            cloud.main(['--root', str(root or self.receiver), *map(str, args)])
        return json.loads(output.getvalue())

    def seal(self, *paths):
        res = self.call('backup', '--store', self.store, '--apply',
                        *(paths or ['demo']), root=self.root)
        return ['--archive', res['archive'], '--sha256', res['sha256']]

    def test_checkpoint_without_git(self):
        first, second = self.paths
        (self.root / 'demo/main.tex').write_text('draft')
        self.mf.write_text(json.dumps(dict(files={first: dict(tier_status='local-archive-only')})))
        with self.assertRaises(ValueError):
            self.call('checkpoint', '--source', self.root)
        preview = self.call('checkpoint', '--source', self.root, first, second, 'demo/main.tex', '.env')
        routes = {item['path']: item['route'] for item in preview['files']}
        self.assertEqual(routes, {first: 'hold-archive-only', second: 'drive-review',
                                  'demo/main.tex': 'git-review', '.env': 'exclude'})
        self.assertFalse((self.receiver / 'demo').exists())
        self.assertFalse(preview['remote_checked'])

    def test_checkpoint_sees_staged_conflict(self):
        def git(*args):
            subprocess.run(['git', '-C', str(self.receiver), '-c', 'user.name=Trial',
                            '-c', 'user.email=trial@example.invalid', '-c', 'commit.gpgsign=false',
                            *args], check=True, capture_output=True)

        git('init', '-q')
        dest = self.receiver / 'run.py'
        dest.write_text('base')
        (self.receiver / '.gitignore').write_text('*.dat\n')
        git('add', 'run.py', '.gitignore')
        git('commit', '-qm', 'Base')
        dest.write_text('staged change')
        git('add', 'run.py')
        dest.write_text('base')
        (self.root / 'run.py').write_text('other version')
        (self.receiver / 'new.tex').write_text('new')
        (self.receiver / 'output.dat').write_bytes(b'ignored')
        self.assertEqual(self.call('checkpoint')['totals'], {'git-review': 2})
        self.assertEqual(self.call('checkpoint', 'output.dat')['totals'], {'drive-review': 1})
        item, = self.call('checkpoint', '--source', self.root, 'run.py')['files']
        self.assertEqual(item['comparison'], 'checkout-has-changes')
        self.assertEqual(dest.read_text(), 'base')
        self.assertEqual(subprocess.check_output(['git', '-C', str(self.receiver), 'show', ':run.py']),
                         b'staged change')

    def test_checkpoint_skips_nested_checkout_and_large_files(self):
        project = self.root / 'other'
        project.mkdir()
        (project / '.git').mkdir()
        (project / 'test.py').write_text('test')
        (self.root / 'big.csv').write_bytes(b'0' * 500001)
        (self.receiver / 'big.csv').write_bytes(b'0')
        result = self.call('checkpoint', '--source', self.root, 'other/test.py', 'big.csv')
        large, script = result['files']
        self.assertEqual(script['route'], 'external-repo')
        self.assertEqual(large['comparison'], 'not-compared')
        self.assertEqual(large['route'], 'manual-review')

    def test_no_mutations_without_apply(self):
        self.call('backup', '--store', self.store, 'demo', root=self.root)
        self.assertFalse(self.store.exists())
        args = self.seal()
        self.assertEqual(self.call('verify', *args)['verified'], 2)
        self.call('restore', *args)
        self.assertFalse(list(self.receiver.iterdir()))

    def test_identical_names_partial_restore_and_reuse(self):
        args = self.seal()
        self.assertEqual(args, self.seal(*reversed(self.paths)))
        self.assertEqual(len(list(self.store.iterdir())), 1)
        self.call('restore', *args, '--apply', 'demo/calculations/b')
        self.assertFalse((self.receiver / self.paths[0]).exists())
        res = self.call('restore', *args, '--apply')
        self.assertEqual(list(res['files'].values()), ['restored', 'matched'])
        for k in self.paths:
            self.assertEqual((self.receiver / k).read_bytes(), (self.root / k).read_bytes())

    def test_versions_and_conflicting_checkout(self):
        first = self.seal()
        (self.root / self.paths[1]).write_bytes(b'new')
        second = self.seal()
        self.assertNotEqual(first, second)
        self.call('restore', *second, '--apply', self.paths[1])
        with self.assertRaisesRegex(ValueError, 'existing local changes'):
            self.call('restore', *first, '--apply')
        self.assertFalse((self.receiver / self.paths[0]).exists())
        self.assertEqual((self.receiver / self.paths[1]).read_bytes(), b'new')
        self.assertEqual(self.call('verify', *first)['verified'], 2)

    def test_damage_before_restore(self):
        args = self.seal()
        archive = Path(args[1])
        archive.write_bytes(archive.read_bytes()[:-1])
        with self.assertRaisesRegex(ValueError, 'SHA-256'):
            self.call('restore', *args, '--apply')
        self.assertFalse(list(self.receiver.iterdir()))

    def test_same_path_other_git_branch(self):
        def git(*cmd):
            subprocess.run(['git', '-C', str(self.root), '-c', 'user.name=Trial',
                            '-c', 'user.email=trial@example.invalid', '-c', 'commit.gpgsign=false',
                            *cmd], check=True, capture_output=True)

        git('init', '-q')
        git('commit', '--allow-empty', '-qm', 'Base')
        git('checkout', '-qb', 'trial-a')
        first = self.seal()
        commit = cloud.revision(self.root)['commit']
        git('checkout', '-qb', 'trial-b')
        path = self.root / self.paths[0]
        path.unlink()
        with self.assertRaisesRegex(ValueError, 'branch differs'):
            self.call('restore', *first, '--apply', self.paths[0], root=self.root)
        self.assertFalse(path.exists())
        with self.assertRaisesRegex(ValueError, 'requested Git commit'):
            self.call('restore', *first, '--expect-commit', '0' * 40, '--apply')
        self.assertFalse(list(self.receiver.iterdir()))
        restored = self.call('restore', *first, '--expect-commit', commit, '--apply')
        self.assertEqual(restored['revision']['branch'], 'trial-a')
        self.assertFalse(restored['checkout_matched'])
        git('checkout', '-q', 'trial-a')
        git('commit', '--allow-empty', '-qm', 'New revision')
        with self.assertRaisesRegex(ValueError, 'revision'):
            self.call('restore', *first, '--apply', self.paths[0], root=self.root)
        self.assertFalse(path.exists())

    def test_changed_source_not_published(self):
        original = cloud.gather
        def moving(root, paths):
            result = original(root, paths)
            (root / self.paths[0]).write_bytes(b'edit')
            return result
        with mock.patch.object(cloud, 'gather', moving), self.assertRaises(ValueError):
            self.seal()
        self.assertFalse(list(self.store.iterdir()))

    def test_unsafe_names_and_secrets(self):
        for name in ('../other', '/other', 'C:/other', 'demo/.git/config', 'x\\y', 'demo/.env',
                     'demo/credentials.json', 'demo/../other', 'demo/file:stream', 'demo//file'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                cloud.safe_path(self.root, name, True)
        with self.assertRaises(ValueError):
            cloud.no_alias(['topic/Plot', 'topic/plot'])
        with self.assertRaises(ValueError):
            self.call('backup', '--store', self.root / 'store', 'demo', '--apply', root=self.root)

    def test_symlink(self):
        try:
            (self.receiver / 'demo').symlink_to(self.root / 'demo', target_is_directory=True)
        except OSError as exc:
            self.skipTest(str(exc))
        args = self.seal()
        with self.assertRaisesRegex(ValueError, 'link'):
            self.call('restore', *args, '--apply')

    def manifest(self, rows, **more):
        self.mf.write_text(json.dumps(dict(files=rows, **more)), encoding='utf-8')

    def test_explicit_status_wins_and_local_hash_is_separate(self):
        a, b = self.paths
        self.manifest({a: {'tier_status': 'local-archive-only', 'drive_id': 'old'},
                       b: {'role_slice': 'missing', 'sha256': '0' * 64}},
                      drive_backed_paths=[a, b, 'demo/file.pdf'])
        (self.receiver / b).parent.mkdir(parents=True)
        (self.receiver / b).write_bytes(b'new')
        status = self.call('status', '--hash-local')
        self.assertEqual(status['declarations'], {'archive-only': 1, 'legacy': 1, 'unknown': 1})
        self.assertEqual(status['local'], {'absent': 2, 'conflict': 1})
        self.assertFalse(status['remote_checked'])

    def test_provider_metadata_keeps_archives_separate(self):
        self.grouped('role_slice')
        meta = self.base / 'metadata.json'
        tar = self.base / 'download.tgz'
        entry = dict(id='demo', size=str(tar.stat().st_size), sha256Checksum=cloud.sha(tar))
        meta.write_text(json.dumps([entry]), encoding='utf-8')
        result = self.call('status', '--metadata', meta, '--summary')
        self.assertEqual(result['supplied_metadata']['counts'], {'slice_matched': 1})
        self.assertEqual(result['local'], {'absent': 2})
        self.assertFalse(result['remote_checked'])
        for change in [{'size': '0'}, {'sha256Checksum': None}, {'trashed': True}]:
            meta.write_text(json.dumps(dict(entry, **change)), encoding='utf-8')
            with self.assertRaises(SystemExit):
                self.call('status', '--metadata', meta)
        data = json.loads(self.mf.read_text(encoding='utf-8'))
        data['bundles'] = {'extra': {'drive_id': 'part2', 'sha256': cloud.sha(tar),
                                     'size_bytes': tar.stat().st_size}}
        self.mf.write_text(json.dumps(data), encoding='utf-8')
        meta.write_text(json.dumps(dict(entry, id='part2')), encoding='utf-8')
        summary = self.call('status', '--metadata', meta)['supplied_metadata']
        self.assertEqual(summary['unindexed'], ['extra'])
        self.assertEqual(summary['counts'], {'bundle_matched': 1, 'not_checked': 1})
        meta.write_text('{"id":"other"}', encoding='utf-8')
        with self.assertRaises(ValueError):
            self.call('status', '--metadata', meta)

    def test_direct_download_requires_digest_and_source(self):
        name = self.paths[0]
        src = self.root / name
        for record in [{'drive_id': 'x'}, {'sha256': cloud.sha(src)},
                       {'drive_id': 'x', 'sha256': '0' * 64},
                       {'drive_id': 'x', 'sha256': cloud.sha(src), 'tier_status': 'local-archive-only'}]:
            self.manifest({name: record})
            with self.assertRaises(ValueError):
                self.call('recover', '--source', src, '--apply', name)
            self.assertFalse((self.receiver / name).exists())
        self.manifest({name: {'drive_id': 'x', 'sha256': cloud.sha(src)}})
        self.call('recover', '--source', src, '--apply', name)
        self.assertEqual((self.receiver / name).read_bytes(), src.read_bytes())

    def grouped(self, kind, invalid=None):
        base = '.' if kind == 'role_slice' else 'demo'
        tar = self.base / 'download.tgz'
        rows = {}
        with tarfile.open(tar, 'w:gz') as tf:
            for name in self.paths:
                data = (self.root / name).read_bytes()
                member = name if base == '.' else name[len(base)+1:]
                info = cloud.archive_info(member, len(data))
                tf.addfile(info, io.BytesIO(data))
                if invalid == 'duplicate':
                    tf.addfile(info, io.BytesIO(data))
                rows[name] = {kind: 'group', 'sha256': hash_bytes(data), 'size_bytes': len(data)}
        if invalid == 'member':
            rows[self.paths[1]]['sha256'] = 'a' * 64
        group = dict(paths=self.paths, drive_id='demo', extract_to=base,
                     sha256=cloud.sha(tar), size_bytes=tar.stat().st_size)
        if invalid == 'container':
            group['sha256'] = 'b' * 64
        self.manifest(rows, **{kind + 's': {'group': group}})
        return ['recover', '--source', tar, '--slice' if base == '.' else '--bundle', 'group']

    def test_role_slice_selective(self):
        args = self.grouped('role_slice')
        self.call(*args, '--apply', self.paths[0])
        self.assertFalse((self.receiver / self.paths[1]).exists())
        self.assertEqual(cloud.sha(self.receiver / self.paths[0]), cloud.sha(self.root / self.paths[0]))

    def test_bootstrap_extract_to(self):
        args = self.grouped('bundle')
        self.call(*args, '--apply', 'demo')
        self.assertEqual([cloud.sha(self.receiver / n) for n in self.paths],
                         [cloud.sha(self.root / n) for n in self.paths])

    def test_broken_archives_do_not_publish(self):
        for case in ['duplicate', 'member', 'container']:
            with self.subTest(case=case), self.assertRaises(ValueError):
                self.call(*self.grouped('role_slice', case), '--apply', 'demo')
            self.assertFalse((self.receiver / 'demo').exists())

    def test_duplicate_or_escaping_manifest_rejected(self):
        for content in ['{"files": {}, "files": {}}', '{"files":{"../other":{"drive_id":"x"}}}']:
            self.mf.write_text(content, encoding='utf-8')
            with self.assertRaises(ValueError):
                self.call('status')


if __name__ == '__main__':
    unittest.main()
