import unittest
from check import check, dictionary


class Checks(unittest.TestCase):
    def test_reorder_and_extra(self):
        self.assertEqual(check({"a": "%1 %2"}, {"a": "%2 %1", "b": ""}), [])

    def test_repeat(self):
        self.assertEqual(check({"a": "%1 %1"}, {"a": "%1"}), ["placeholder mismatch: a"])

    def test_missing(self):
        self.assertEqual(check({"a": ""}, {}), ["missing: a"])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            dictionary([("a", ""), ("a", "")])
