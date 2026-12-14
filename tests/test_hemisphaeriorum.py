"""Cross-chapter controls, including a separate allocation test on new masks."""
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1] / "research" / "principia_hemisphaeriorum"


def load(name):
    spec = spec_from_file_location("hemi_" + name, ROOT / (name + ".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bridge, exp, repair, verify = map(load, ("bridge", "experiments", "reconcile", "verify"))


class HemisphaeriorumControls(unittest.TestCase):
    def test_critical_window(self):
        # D3 and B1. Compare exact words on either side and inside the window.
        for x, stable, useful in ((F(3, 5), False, True), (F(5, 8), True, True),
                                   (F(2, 3), True, False)):
            self.assertEqual((1-x*x)*F(8, 5) < 1, stable)
            self.assertEqual(bridge.independent(x, -x, F(3, 4)) <
                             bridge.independent(0, 0, F(3, 4)), useful)

    def test_pool_needs_opportunity(self):
        self.assertEqual(bridge.independent(1, -1, 0), 1)
        self.assertEqual(bridge.independent(1, -1, 1), 0)
        self.assertEqual(bridge.independent(1, 1, 1), 1)

    def test_same_marginals_different_pairing(self):
        for q in (F(0), F(4, 5), F(1)):
            for flip, expected in ((1, 2), (-1, 0)):
                self.assertEqual(sum(bridge.failure(a, (a[0], flip*a[1]), q)
                                     for a in bridge.WORDS), expected)

    def test_permission_and_deadline(self):
        cases = [("AB", False, True, True), ("AB", True, False, False),
                 ("ABA", True, False, True), ("ABA", True, True, False),
                 ("BBB", False, False, False)]
        for schedule, strong, masked, expected in cases:
            self.assertEqual(repair.wins(repair.WORLDS, schedule, strong, masked), expected)

    def test_incomplete_factorial_rejected(self):
        with self.assertRaises(ValueError):
            exp.coefficient(dict.fromkeys(exp.CELLS[:-1]))

    def test_receipt_and_export_mutations(self):
        with self.assertRaises(ValueError):
            verify.check("bridge", "exact", "edited")
        with self.assertRaises(ValueError):
            verify.raw_audit(b"", {"branch": {}})

    def test_all_masks_at_fixed_intervention(self):
        # A new asymmetric graph. Vary all 16 realizations at fixed protocol.
        # The response must depend on the aligned product alone. Check the
        # initial effect without using the generator's transport function.
        net = ((2,), (0, 3), (1, 4), (2,), (), (0, 6), (5,), (8,), (7,))
        groups = {}
        for a, b, p, k in product((-1, 1), repeat=4):
            c = a*b*p*k
            board = exp.packet(a, b, p, k)
            cell = (c, 1, 1, 1, -1, 1)
            path = exp.trace("paired", net, cell, board)
            self.assertEqual(path[0][0], (F(-1, 8)+1+4*c)/12)
            self.assertEqual(path, groups.setdefault(c, path))
            self.assertEqual(path, exp.trace("value_history", net, cell, board))
            # The scoring label is not a controller input.
            self.assertEqual(path, exp.trace("paired", net, (-c, *cell[1:]), board))
        self.assertNotEqual(groups[-1][0][0], groups[1][0][0])
        for t in range(exp.TICKS):
            for actor in (4, 7, 8):
                self.assertEqual(groups[-1][t][actor], groups[1][t][actor])
