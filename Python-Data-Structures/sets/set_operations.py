
def create_set(items):
    return set(items)


def add_item(items, value):
    items.add(value)
    return items


def remove_item(items, value):
    items.discard(value)
    return items


def union(first, second):
    return first | second


def intersection(first, second):
    return first & second


def difference(first, second):
    return first - second


def symmetric_difference(first, second):
    return first ^ second


def is_subset(first, second):
    return first.issubset(second)


def is_superset(first, second):
    return first.issuperset(second)


def are_disjoint(first, second):
    return first.isdisjoint(second)


def remove_duplicates(items):
    return list(dict.fromkeys(items))


def set_to_list(items):
    return list(items)
