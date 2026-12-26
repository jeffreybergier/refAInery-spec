"""Regression checks for the unversioned integration workspace."""

import json
from pathlib import Path
import runpy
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
        self.source.write_text('fixture')
        self.dest = self.root / 'stage'

    def test_only_named_tests_are_staged_and_fingerprinted(self):
        (self.source.parent / 'other.mjs').write_text('not a test')
        result = snapshot(self.root, self.config, self.dest)
        self.assertIsNone(result['head'])
        self.assertIsNone(result['dirty'])
        self.assertEqual(result['production_files'], [])
        self.assertEqual(list(self.dest.rglob('*.mjs')), [self.dest / 'scripts/test-mess-send.mjs'])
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


if __name__ == '__main__':
    unittest.main()
