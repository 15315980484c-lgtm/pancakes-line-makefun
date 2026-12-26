"""Tests for the one-line pancake recipe entry."""

import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length_within_limits(self):
        self.assertGreaterEqual(len(ENTRY), 150)
        self.assertLessEqual(len(ENTRY), 195)

    def test_one_line_one_sentence(self):
        self.assertNotIn("\n", ENTRY)
        self.assertTrue(ENTRY.endswith("."))

    def test_required_cues_present(self):
        for keyword in (
            "200g flour",
            "240ml milk",
            "baking powder",
            "rest 10min",
            "190C",
            "flip",
            "bubbles pop",
            "60s more",
            "lumpy",
        ):
            self.assertIn(keyword, ENTRY)

    def test_trick_lands_last(self):
        self.assertTrue(ENTRY.endswith("leave it lumpy, never smooth."))


if __name__ == "__main__":
    unittest.main()
