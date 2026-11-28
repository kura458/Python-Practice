
def reverse_string(text):
    return text[::-1]


def count_character(text, character):
    return text.count(character)


def find_substring(text, substring):
    return text.find(substring)


def contains_substring(text, substring):
    return substring in text


def split_string(text, separator=None):
    return text.split(separator)


def join_strings(items, separator=" "):
    return separator.join(items)


def replace_text(text, old, new):
    return text.replace(old, new)


def remove_spaces(text):
    return text.strip()


def normalize_text(text):
    return text.strip().lower()


def is_palindrome(text):
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def word_count(text):
    return len(text.split())


def capitalize_words(text):
    return text.title()
