
import unittest

from dictionaries.dictionary_operations import (
    create_dictionary,
    access_value,
    add_item as add_dictionary_item,
    update_item as update_dictionary_item,
    delete_item as delete_dictionary_item,
    merge_dictionaries,
    invert_dictionary,
    filter_dictionary,
)

from dictionaries.dictionary_methods import (
    get_keys,
    get_values,
    get_items,
    clear_dictionary,
    copy_dictionary,
)

from tuples.tuple_operations import (
    create_tuple,
    access_item,
    slice_tuple,
    concatenate_tuples,
    tuple_to_list,
)

from tuples.tuple_methods import (
    count_item as count_tuple_item,
    find_index,
    sort_tuple,
    reverse_tuple,
)

from sets.set_operations import (
    create_set,
    union,
    intersection,
    difference,
    symmetric_difference,
    is_subset,
    are_disjoint,
    remove_duplicates as remove_set_duplicates,
)

from lists.list_operations import (
    create_list,
    append_item,
    insert_item,
    remove_item,
    find_item,
    sort_list,
    reverse_list,
    remove_duplicates as remove_list_duplicates,
)

from strings.string_operations import (
    reverse_string,
    count_character,
    find_substring,
    split_string,
    join_strings,
    replace_text,
    is_palindrome,
    word_count,
)

from collections_tools.counter_examples import (
    count_items,
    most_common_items,
)

from collections_tools.deque_examples import (
    create_deque,
    add_left,
    add_right,
    remove_left,
    remove_right,
)


class TestDictionaries(unittest.TestCase):

    def setUp(self):
        self.data = {"name": "Kura", "age": 22}

    def test_create_dictionary(self):
        self.assertIsInstance(create_dictionary(), dict)

    def test_access_value(self):
        self.assertEqual(access_value(self.data, "name"), "Kura")

    def test_add_item(self):
        add_dictionary_item(self.data, "city", "Debre Birhan")
        self.assertEqual(self.data["city"], "Debre Birhan")

    def test_update_item(self):
        self.assertTrue(update_dictionary_item(self.data, "age", 23))
        self.assertEqual(self.data["age"], 23)

    def test_delete_item(self):
        self.assertTrue(delete_dictionary_item(self.data, "age"))
        self.assertNotIn("age", self.data)

    def test_merge_dictionaries(self):
        result = merge_dictionaries({"a": 1}, {"b": 2})
        self.assertEqual(result, {"a": 1, "b": 2})

    def test_invert_dictionary(self):
        self.assertEqual(invert_dictionary({"a": 1}), {1: "a"})

    def test_filter_dictionary(self):
        result = filter_dictionary({"a": 10, "b": 3}, 5)
        self.assertEqual(result, {"a": 10})

    def test_dictionary_methods(self):
        self.assertEqual(get_keys(self.data), ["name", "age"])
        self.assertEqual(get_values(self.data), ["Kura", 22])
        self.assertEqual(get_items(self.data), list(self.data.items()))

    def test_copy_and_clear(self):
        copied = copy_dictionary(self.data)
        self.assertEqual(copied, self.data)
        clear_dictionary(copied)
        self.assertEqual(copied, {})


class TestTuples(unittest.TestCase):

    def setUp(self):
        self.data = (10, 20, 30, 20, 40)

    def test_create_tuple(self):
        self.assertEqual(create_tuple([1, 2]), (1, 2))

    def test_access_item(self):
        self.assertEqual(access_item(self.data, 0), 10)

    def test_slice_tuple(self):
        self.assertEqual(slice_tuple(self.data, 1, 3), (20, 30))

    def test_concatenate(self):
        self.assertEqual(concatenate_tuples((1, 2), (3, 4)), (1, 2, 3, 4))

    def test_tuple_methods(self):
        self.assertEqual(count_tuple_item(self.data, 20), 2)
        self.assertEqual(find_index(self.data, 30), 2)
        self.assertEqual(find_index(self.data, 99), -1)

    def test_sort_and_reverse(self):
        self.assertEqual(sort_tuple((3, 1, 2)), (1, 2, 3))
        self.assertEqual(reverse_tuple((1, 2, 3)), (3, 2, 1))

    def test_tuple_to_list(self):
        self.assertEqual(tuple_to_list((1, 2)), [1, 2])


class TestSets(unittest.TestCase):

    def test_create_set(self):
        self.assertEqual(create_set([1, 1, 2, 3]), {1, 2, 3})

    def test_union(self):
        self.assertEqual(union({1, 2}, {2, 3}), {1, 2, 3})

    def test_intersection(self):
        self.assertEqual(intersection({1, 2}, {2, 3}), {2})

    def test_difference(self):
        self.assertEqual(difference({1, 2, 3}, {2, 3}), {1})

    def test_symmetric_difference(self):
        self.assertEqual(
            symmetric_difference({1, 2}, {2, 3}),
            {1, 3}
        )

    def test_subset_and_disjoint(self):
        self.assertTrue(is_subset({1, 2}, {1, 2, 3}))
        self.assertTrue(are_disjoint({1, 2}, {3, 4}))

    def test_remove_duplicates(self):
        self.assertEqual(
            set(remove_set_duplicates([1, 1, 2, 2, 3])),
            {1, 2, 3}
        )


class TestLists(unittest.TestCase):

    def setUp(self):
        self.data = [10, 20, 30]

    def test_create_list(self):
        self.assertEqual(create_list((1, 2)), [1, 2])

    def test_append_and_insert(self):
        append_item(self.data, 40)
        insert_item(self.data, 0, 5)
        self.assertEqual(self.data, [5, 10, 20, 30, 40])

    def test_remove_item(self):
        self.assertTrue(remove_item(self.data, 20))
        self.assertFalse(remove_item(self.data, 99))

    def test_find_item(self):
        self.assertEqual(find_item(self.data, 20), 1)
        self.assertEqual(find_item(self.data, 99), -1)

    def test_sort_and_reverse(self):
        self.assertEqual(sort_list([3, 1, 2]), [1, 2, 3])
        self.assertEqual(reverse_list([1, 2, 3]), [3, 2, 1])

    def test_remove_duplicates(self):
        self.assertEqual(remove_list_duplicates([1, 1, 2, 3, 3]), [1, 2, 3])


class TestStrings(unittest.TestCase):

    def test_reverse_string(self):
        self.assertEqual(reverse_string("python"), "nohtyp")

    def test_count_character(self):
        self.assertEqual(count_character("banana", "a"), 3)

    def test_find_substring(self):
        self.assertEqual(find_substring("hello world", "world"), 6)

    def test_split_and_join(self):
        self.assertEqual(split_string("one two"), ["one", "two"])
        self.assertEqual(join_strings(["one", "two"]), "one two")

    def test_replace_text(self):
        self.assertEqual(replace_text("hello world", "world", "Python"), "hello Python")

    def test_palindrome(self):
        self.assertTrue(is_palindrome("madam"))
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("Python"))

    def test_word_count(self):
        self.assertEqual(word_count("Python is easy"), 3)


class TestCollections(unittest.TestCase):

    def test_counter(self):
        result = count_items([1, 1, 2, 3])
        self.assertEqual(result[1], 2)

    def test_most_common(self):
        result = most_common_items(["a", "b", "a"], 1)
        self.assertEqual(result, [("a", 2)])

    def test_deque_operations(self):
        queue = create_deque([20, 30])
        add_left(queue, 10)
        add_right(queue, 40)

        self.assertEqual(list(queue), [10, 20, 30, 40])
        self.assertEqual(remove_left(queue), 10)
        self.assertEqual(remove_right(queue), 40)


if __name__ == "__main__":
    unittest.main()
