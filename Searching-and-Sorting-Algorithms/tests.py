
import unittest

from searching import SEARCH_ALGORITHMS
from sorting import SORT_ALGORITHMS


class SearchingTests(unittest.TestCase):

    def test_all_search_algorithms(self):
        numbers = [20, 5, 12, 8, 30]
        target = 12

        for name, algorithm in SEARCH_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertNotEqual(algorithm(numbers, target), -1)

    def test_search_missing_value(self):
        numbers = [20, 5, 12, 8, 30]

        for name, algorithm in SEARCH_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertEqual(algorithm(numbers, 100), -1)

    def test_search_empty_list(self):
        for name, algorithm in SEARCH_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertEqual(algorithm([], 10), -1)


class SortingTests(unittest.TestCase):

    def test_all_sort_algorithms(self):
        numbers = [33, -5, 89, 2, 67, 0, -10]
        expected = [-10, -5, 0, 2, 33, 67, 89]

        for name, algorithm in SORT_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertEqual(algorithm(numbers), expected)

    def test_empty_list(self):
        for name, algorithm in SORT_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertEqual(algorithm([]), [])

    def test_duplicates(self):
        numbers = [5, 2, 5, 1, 2, 1]
        expected = [1, 1, 2, 2, 5, 5]

        for name, algorithm in SORT_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                self.assertEqual(algorithm(numbers), expected)

    def test_original_list_is_not_modified(self):
        numbers = [9, 3, 7, 1]
        original = numbers.copy()

        for name, algorithm in SORT_ALGORITHMS.values():
            with self.subTest(algorithm=name):
                algorithm(numbers)
                self.assertEqual(numbers, original)


if __name__ == "__main__":
    unittest.main(verbosity=2)
