
def copy_set(items):
    return items.copy()


def clear_set(items):
    items.clear()
    return items


def set_size(items):
    return len(items)


def contains_item(items, value):
    return value in items


def update_set(items, other):
    items.update(other)
    return items


def pop_item(items):
    if items:
        return items.pop()
    return None
