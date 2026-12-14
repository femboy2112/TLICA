"""Expose existing calibration suites at the documented discovery path."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / 'research' / 'principia_observatoris'
SPEC = importlib.util.spec_from_file_location('observer_verify', PACKET / 'verify.py')
verify = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verify)


class ObserverControls(unittest.TestCase):
    def test_reject_bad_receipts(self):
        for src in ('{}', '[]', '{"status":"FAIL"}', '{"a":0,"a":1}',
                    '{"a":NaN}', '{"status":"PASS","a":{"k":1,"k":1}}'):
            with self.subTest(src=src), self.assertRaises(ValueError):
                verify.canonical(src)

    def test_reordering_has_no_effect(self):
        self.assertEqual(verify.canonical('{"b":1,"a":2}'),
                         verify.canonical('{"a":2,"b":1}'))

    def test_mutated_receipt_is_rejected(self):
        data = json.loads((PACKET / 'receipts' / 'replay.json').read_text())
        data['total'] -= 1
        with patch.object(verify, 'execute', return_value=json.dumps(data)), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(ValueError):
            verify.check('replay')


def load_tests(loader, tests, pattern):
    scripts = str(ROOT / 'scripts')
    tests.addTests(unittest.TestLoader().discover(scripts, top_level_dir=scripts))
    return tests
