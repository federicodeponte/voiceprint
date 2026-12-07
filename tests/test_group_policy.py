import unittest
import numpy as np
from voiceprint.group_policy import name_groups

class ComparatorTests(unittest.TestCase):
    def run_case(self, activity, vectors):
        return name_groups(np.array(vectors, dtype=float), np.arange(len(vectors)),
            np.array(activity, dtype=bool), np.eye(3), ["synthetic-a", "synthetic-b", "synthetic-c"],
            1.0, 0.25, 6)

    def test_solo(self):
        out = self.run_case([[1]*600], [[1,0,0]])
        self.assertEqual([name for name, _ in out], ["synthetic-a"])
        self.assertEqual(int(out[0][1].sum()), 600)

    def test_overlap_abstains(self):
        self.assertEqual(self.run_case([[1]*600,[1]*600], [[1,0,0],[0,1,0]]), [])

    def test_ambiguous_abstains(self):
        a = 1 / np.sqrt(2)
        self.assertEqual(self.run_case([[1]*600], [[a,a,0]]), [])

    def test_short_abstains(self):
        self.assertEqual(self.run_case([[1]*599], [[1,0,0]]), [])

if __name__ == "__main__":
    unittest.main()
