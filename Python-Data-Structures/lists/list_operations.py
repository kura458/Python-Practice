
def create_list(items):
    return list(items)


def append_item(items, value):
    items.append(value)
    return items


def insert_item(items, index, value):
    items.insert(index, value)
    return items


def remove_item(items, value):
    if value in items:
        items.remove(value)
        return True
    return False


def remove_at(items, index):
    if -len(items) <= index < len(items):
        return items.pop(index)
    return None


def find_item(items, value):
    try:
        return items.index(value)
    except ValueError:
        return -1


def slice_list(items, start, end):
    return items[start:end]


def concatenate_lists(first, second):
    return first + second


def reverse_list(items):
    return items[::-1]


def sort_list(items):
    return sorted(items)


def remove_duplicates(items):
    return list(dict.fromkeys(items))
