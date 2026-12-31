"""Tests for gradebook.py. All four fail until the bugs are fixed."""
import unittest

import gradebook


class GradebookTest(unittest.TestCase):
    def test_average(self):
        self.assertEqual(gradebook.average([2, 4, 6]), 4)

    def test_highest_of_negative_numbers(self):
        self.assertEqual(gradebook.highest([-5, -2, -9]), -2)

    def test_pass_mark_counts_as_passed(self):
        self.assertEqual(gradebook.count_passed([49, 50, 51]), 2)

    def test_new_lists_are_separate(self):
        gradebook.add_student("Ali")
        self.assertEqual(gradebook.add_student("Sara"), ["Sara"])


if __name__ == "__main__":
    unittest.main()
