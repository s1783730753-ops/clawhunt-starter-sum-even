import unittest

from sum_even import sum_even


class SumEvenTests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(sum_even([3, 1, 4, 1, 5, 9, 2, 6]), 12)

    def test_empty_and_negative(self):
        self.assertEqual(sum_even([]), 0)
        self.assertEqual(sum_even([-2, -3, 0, 5]), -2)


if __name__ == "__main__":
    unittest.main()