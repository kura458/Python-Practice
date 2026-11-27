
import unittest

from linked_list import SinglyLinkedList, DoublyLinkedList


class TestSinglyLinkedList(unittest.TestCase):

    def setUp(self):
        self.linked_list = SinglyLinkedList()

    def test_empty_list(self):
        self.assertTrue(self.linked_list.is_empty())
        self.assertEqual(len(self.linked_list), 0)

    def test_append(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertEqual(self.linked_list.to_list(), [10, 20])

    def test_prepend(self):
        self.linked_list.append(20)
        self.linked_list.prepend(10)
        self.assertEqual(self.linked_list.to_list(), [10, 20])

    def test_insert_at(self):
        self.linked_list.append(10)
        self.linked_list.append(30)
        self.linked_list.insert_at(1, 20)
        self.assertEqual(self.linked_list.to_list(), [10, 20, 30])

    def test_insert_invalid_index(self):
        with self.assertRaises(IndexError):
            self.linked_list.insert_at(1, 10)

    def test_search(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertEqual(self.linked_list.search(20), 1)
        self.assertEqual(self.linked_list.search(99), -1)

    def test_get(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertEqual(self.linked_list.get(1), 20)

    def test_remove(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertTrue(self.linked_list.remove(10))
        self.assertEqual(self.linked_list.to_list(), [20])

    def test_remove_missing(self):
        self.assertFalse(self.linked_list.remove(99))

    def test_delete_at(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)
        self.assertEqual(self.linked_list.delete_at(1), 20)
        self.assertEqual(self.linked_list.to_list(), [10, 30])

    def test_reverse(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)
        self.linked_list.reverse()
        self.assertEqual(self.linked_list.to_list(), [30, 20, 10])


class TestDoublyLinkedList(unittest.TestCase):

    def setUp(self):
        self.linked_list = DoublyLinkedList()

    def test_empty_list(self):
        self.assertTrue(self.linked_list.is_empty())
        self.assertEqual(len(self.linked_list), 0)

    def test_append(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertEqual(self.linked_list.to_list(), [10, 20])
        self.assertEqual(self.linked_list.to_reverse_list(), [20, 10])

    def test_prepend(self):
        self.linked_list.append(20)
        self.linked_list.prepend(10)
        self.assertEqual(self.linked_list.to_list(), [10, 20])

    def test_insert_at(self):
        self.linked_list.append(10)
        self.linked_list.append(30)
        self.linked_list.insert_at(1, 20)
        self.assertEqual(self.linked_list.to_list(), [10, 20, 30])

    def test_search(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertEqual(self.linked_list.search(20), 1)
        self.assertEqual(self.linked_list.search(99), -1)

    def test_get(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)
        self.assertEqual(self.linked_list.get(2), 30)

    def test_remove_head(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertTrue(self.linked_list.remove(10))
        self.assertEqual(self.linked_list.to_list(), [20])
        self.assertEqual(self.linked_list.to_reverse_list(), [20])

    def test_remove_tail(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.assertTrue(self.linked_list.remove(20))
        self.assertEqual(self.linked_list.to_list(), [10])

    def test_remove_only_node(self):
        self.linked_list.append(10)
        self.assertTrue(self.linked_list.remove(10))
        self.assertTrue(self.linked_list.is_empty())

    def test_remove_missing(self):
        self.assertFalse(self.linked_list.remove(99))

    def test_delete_at(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)
        self.assertEqual(self.linked_list.delete_at(1), 20)
        self.assertEqual(self.linked_list.to_list(), [10, 30])

    def test_reverse(self):
        self.linked_list.append(10)
        self.linked_list.append(20)
        self.linked_list.append(30)
        self.linked_list.reverse()
        self.assertEqual(self.linked_list.to_list(), [30, 20, 10])
        self.assertEqual(self.linked_list.to_reverse_list(), [10, 20, 30])


if __name__ == "__main__":
    unittest.main()
