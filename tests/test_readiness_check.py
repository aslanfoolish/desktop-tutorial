import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from readiness_check import score_answers, verdict  # noqa: E402


class TestReadinessCheck(unittest.TestCase):
    def test_perfect_score_is_ready(self):
        self.assertEqual(score_answers([2] * 10), 20)
        self.assertEqual(verdict(20)[0], "ready")

    def test_zero_score_is_wrong_loop(self):
        self.assertEqual(score_answers([0] * 10), 0)
        self.assertEqual(verdict(0)[0], "wrong loop")

    def test_bands(self):
        self.assertEqual(verdict(16)[0], "ready")
        self.assertEqual(verdict(12)[0], "nearly ready")
        self.assertEqual(verdict(8)[0], "not yet")

    def test_rejects_wrong_length(self):
        with self.assertRaises(ValueError):
            score_answers([2, 2])

    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            score_answers([3] + [1] * 9)


if __name__ == "__main__":
    unittest.main()
