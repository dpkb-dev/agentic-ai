import unittest

from binary_search import binary_search_iterative, binary_search_recursive


class TestBinarySearch(unittest.TestCase):
    def setUp(self):
        self.arr = list(range(1, 11))  # [1..10]

    def test_iterative_found(self):
        self.assertEqual(binary_search_iterative(self.arr, 7), 6)

    def test_iterative_missing(self):
        self.assertEqual(binary_search_iterative(self.arr, 999), -1)

    def test_recursive_found(self):
        self.assertEqual(binary_search_recursive(self.arr, 7), 6)

    def test_recursive_missing(self):
        self.assertEqual(binary_search_recursive(self.arr, 999), -1)


if __name__ == '__main__':
    unittest.main()
