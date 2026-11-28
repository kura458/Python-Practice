
from collections import deque


def create_deque(items=()):
    return deque(items)


def add_left(items, value):
    items.appendleft(value)
    return items


def add_right(items, value):
    items.append(value)
    return items


def remove_left(items):
    return items.popleft() if items else None


def remove_right(items):
    return items.pop() if items else None


def rotate_items(items, steps=1):
    items.rotate(steps)
    return items


def deque_to_list(items):
    return list(items)
