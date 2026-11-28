
from collections import Counter


def count_items(items):
    return Counter(items)


def most_common_items(items, count=3):
    return Counter(items).most_common(count)


def count_characters(text):
    return Counter(text)


def count_words(text):
    return Counter(text.lower().split())
