
def linear_search(items, target):
    """Search an unsorted list. Return the original index or -1."""
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1


def binary_search(items, target):
    """Binary search on a sorted copy. Return its index or -1."""
    data = sorted(items)
    low, high = 0, len(data) - 1

    while low <= high:
        mid = (low + high) // 2

        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def jump_search(items, target):
    """Jump search on a sorted copy."""
    data = sorted(items)
    n = len(data)

    if n == 0:
        return -1

    step = int(n ** 0.5)
    previous = 0
    current = step

    while previous < n and data[min(current, n) - 1] < target:
        previous = current
        current += step

        if previous >= n:
            return -1

    for i in range(previous, min(current, n)):
        if data[i] == target:
            return i

    return -1


def interpolation_search(items, target):
    """Interpolation search on a sorted copy."""
    data = sorted(items)
    low = 0
    high = len(data) - 1

    while low <= high and data[low] <= target <= data[high]:
        if data[low] == data[high]:
            return low if data[low] == target else -1

        position = low + int(
            (target - data[low]) * (high - low)
            / (data[high] - data[low])
        )

        if data[position] == target:
            return position
        elif data[position] < target:
            low = position + 1
        else:
            high = position - 1

    return -1


def exponential_search(items, target):
    """Exponential search on a sorted copy."""
    data = sorted(items)
    n = len(data)

    if n == 0:
        return -1

    if data[0] == target:
        return 0

    bound = 1
    while bound < n and data[bound] < target:
        bound *= 2

    low = bound // 2
    high = min(bound, n - 1)

    while low <= high:
        mid = (low + high) // 2

        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def fibonacci_search(items, target):
    """Fibonacci search on a sorted copy."""
    data = sorted(items)
    n = len(data)

    if n == 0:
        return -1

    fib2 = 0
    fib1 = 1
    fib = fib2 + fib1

    while fib < n:
        fib2 = fib1
        fib1 = fib
        fib = fib2 + fib1

    offset = -1

    while fib > 1:
        i = min(offset + fib2, n - 1)

        if data[i] < target:
            fib = fib1
            fib1 = fib2
            fib2 = fib - fib1
            offset = i

        elif data[i] > target:
            fib = fib2
            fib1 = fib1 - fib2
            fib2 = fib - fib1

        else:
            return i

    if fib1 and offset + 1 < n and data[offset + 1] == target:
        return offset + 1

    return -1


SEARCH_ALGORITHMS = {
    "1": ("Linear Search", linear_search),
    "2": ("Binary Search", binary_search),
    "3": ("Jump Search", jump_search),
    "4": ("Interpolation Search", interpolation_search),
    "5": ("Exponential Search", exponential_search),
    "6": ("Fibonacci Search", fibonacci_search),
}
