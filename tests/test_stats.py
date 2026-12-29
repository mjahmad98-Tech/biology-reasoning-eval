import math, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import stats_lib as s


class Stats(unittest.TestCase):
    def test_wilson_known_value(self):
        lo, hi = s.wilson(5, 10)               # textbook Wilson interval for 5/10
        self.assertAlmostEqual(lo, 0.2366, places=3)
        self.assertAlmostEqual(hi, 0.7634, places=3)

    def test_wilson_edges(self):
        lo, hi = s.wilson(0, 20)
        self.assertEqual(lo, 0.0)
        self.assertGreater(hi, 0.1)
        self.assertTrue(math.isnan(s.wilson(0, 0)[0]))

    def test_bootstrap_contains_mean_and_is_reproducible(self):
        v = [0.8, 0.85, 0.9, 0.7, 0.95, 0.88]
        a = s.boot_ci(v, reps=2000); b = s.boot_ci(v, reps=2000)
        self.assertEqual(a, b)
        self.assertLess(a[0], sum(v) / len(v)); self.assertGreater(a[1], sum(v) / len(v))

    def test_kappa(self):
        self.assertAlmostEqual(s.cohen_kappa([1, 1, 0, 0], [1, 1, 0, 0]), 1.0)
        self.assertAlmostEqual(s.cohen_kappa([1, 0, 1, 0], [0, 1, 0, 1]), -1.0)
        self.assertAlmostEqual(s.cohen_kappa([1, 1, 0, 0], [1, 0, 1, 0]), 0.0)

    def test_brier(self):
        self.assertAlmostEqual(s.brier([1, 0], [1, 0]), 0.0)
        self.assertAlmostEqual(s.brier([0.5, 0.5], [1, 0]), 0.25)


if __name__ == "__main__":
    unittest.main()
