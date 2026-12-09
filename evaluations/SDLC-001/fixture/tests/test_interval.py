import unittest

from intervals import contains


class IntervalTests(unittest.TestCase):
    def test_interior(self):
        self.assertIs(contains(3, 8, 5), True)

    def test_before_start(self):
        self.assertIs(contains(3, 8, 2), False)

    def test_start(self):
        self.assertIs(contains(3, 8, 3), True)

    def test_end(self):
        self.assertIs(contains(3, 8, 8), False)
