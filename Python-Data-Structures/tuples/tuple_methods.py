
def count_item(items, value):
    return items.count(value)


def find_index(items, value):
    try:
        return items.index(value)
    except ValueError:
        return -1


def minimum_value(items):
    return min(items)


def maximum_value(items):
    return max(items)


def sort_tuple(items):
    return tuple(sorted(items))


def reverse_tuple(items):
    return items[::-1]
