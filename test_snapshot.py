"""Regression checks for the staged traceability inventory."""

import json
from pathlib import Path
import runpy
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent
snapshot = runpy.run_path(str(ROOT / 'check'))['snapshot']


class IntegrationSnapshot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.config = json.loads((ROOT / 'components.json').read_text())['INTEGRATION']
        self.source = self.root / 'scripts/test-mess-send.mjs'
        self.source.parent.mkdir()
        for name in self.config['test_files']:
            (self.root / name).write_text(name)
        self.dest = self.root / 'stage'

    def test_only_named_tests_are_staged_and_fingerprinted(self):
        (self.source.parent / 'other.mjs').write_text('not a test')
        result = snapshot(self.root, self.config, self.dest)
        self.assertIsNone(result['head'])
        self.assertIsNone(result['dirty'])
        self.assertEqual(result['production_files'], [])
        staged = sorted(str(path.relative_to(self.dest)) for path in self.dest.rglob('*.mjs'))
        self.assertEqual(staged, sorted(self.config['test_files']))
        self.assertIn('scripts/test-mess-send.mjs', staged)
        self.assertIn('scripts/test-document-read.mjs', staged)
        self.assertIn('scripts/test-mail-documents.mjs', staged)
        self.source.write_text('changed')
        self.assertNotEqual(result['snapshot_sha256'], snapshot(self.root, self.config, self.dest)['snapshot_sha256'])

    def test_no_production_roots_or_escaping_paths(self):
        for change in [{'production_roots': ['scripts']}, {'test_files': []},
                       {'test_files': ['../other.mjs']}, {'test_files': [str(self.source)]}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                snapshot(self.root, self.config | change, self.dest)

    def test_missing_and_symlinked_tests_fail(self):
        self.source.unlink()
        with self.assertRaises(ValueError):
            snapshot(self.root, self.config, self.dest)
        self.source.symlink_to(__file__)
        with self.assertRaises(ValueError):
            snapshot(self.root, self.config, self.dest)


class HelmSnapshot(unittest.TestCase):
    def test_platform_sources_and_explicit_tests_have_separate_scopes(self):
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp).resolve()
            repo = workspace / 'helm'
            subprocess.run(['git', 'init', '--quiet', str(repo)], check=True)
            config = json.loads((ROOT / 'components.json').read_text())['HELM']
            production = ['source/iOS/composer.m', 'source/native/document_wire.h',
                          'source/native/podcast_cache.inc', 'source/shared/markdown.c',
                          'source/web/document_io.h']
            excluded = ['source/tests/unregistered.c', 'source/deps/md4c/md4c.c']
            for path in production + excluded + config['test_files']:
                file = repo / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(path)
            subprocess.run(['git', '-C', str(repo), 'add', '.'], check=True)
            # Give the temporary checkout a HEAD without running commit hooks.
            tree = subprocess.check_output(['git', '-C', str(repo), 'write-tree'], text=True).strip()
            head = subprocess.check_output(
                ['git', '-C', str(repo), '-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid',
                 'commit-tree', tree, '-m', 'snapshot fixture'], text=True).strip()
            subprocess.run(['git', '-C', str(repo), 'update-ref', 'HEAD', head], check=True)

            dest = workspace / 'stage'
            result = snapshot(repo, config, dest)
            self.assertEqual(result['production_files'], sorted(production))
            for test in ('source/tests/document_test.c', 'source/tests/test_document_store.c',
                         'source/tests/system/document.test.mjs'):
                self.assertIn(test, result['test_files'])
                self.assertEqual((dest / test).read_text(), test)
            for path in excluded:
                self.assertFalse((dest / path).exists())


if __name__ == '__main__':
    unittest.main()
