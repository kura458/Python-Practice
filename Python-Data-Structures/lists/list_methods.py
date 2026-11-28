
def count_item(items, value):
    return items.count(value)


def extend_list(items, other):
    items.extend(other)
    return items


def clear_list(items):
    items.clear()
    return items


def copy_list(items):
    return items.copy()


def list_length(items):
    return len(items)


def list_sum(items):
    return sum(items)


def list_minimum(items):
    return min(items) if items else None


def list_maximum(items):
    return max(items) if items else None
