
def bubble_sort(items):
    data = items.copy()
    n = len(data)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break

    return data


def selection_sort(items):
    data = items.copy()

    for i in range(len(data)):
        min_index = i

        for j in range(i + 1, len(data)):
            if data[j] < data[min_index]:
                min_index = j

        if min_index != i:
            data[i], data[min_index] = data[min_index], data[i]

    return data


def insertion_sort(items):
    data = items.copy()

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key

    return data


def merge_sort(items):
    if len(items) <= 1:
        return items.copy()

    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def quick_sort(items):
    if len(items) <= 1:
        return items.copy()

    pivot = items[0]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]

    return quick_sort(less) + equal + quick_sort(greater)


def heap_sort(items):
    data = items.copy()
    n = len(data)

    def heapify(size, root):
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < size and data[left] > data[largest]:
            largest = left

        if right < size and data[right] > data[largest]:
            largest = right

        if largest != root:
            data[root], data[largest] = data[largest], data[root]
            heapify(size, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        data[0], data[i] = data[i], data[0]
        heapify(i, 0)

    return data


def counting_sort(items):
    if not items:
        return []

    counts = {}

    for number in items:
        counts[number] = counts.get(number, 0) + 1

    result = []

    for number in range(min(counts), max(counts) + 1):
        result.extend([number] * counts.get(number, 0))

    return result


def radix_sort(items):
    if not items:
        return []

    def sort_nonnegative(numbers):
        data = numbers.copy()
        maximum = max(data)
        place = 1

        while maximum // place > 0:
            output = [0] * len(data)
            counts = [0] * 10

            for number in data:
                digit = (number // place) % 10
                counts[digit] += 1

            for i in range(1, 10):
                counts[i] += counts[i - 1]

            for number in reversed(data):
                digit = (number // place) % 10
                counts[digit] -= 1
                output[counts[digit]] = number

            data = output
            place *= 10

        return data

    negatives = [-x for x in items if x < 0]
    positives = [x for x in items if x >= 0]

    sorted_negatives = sort_nonnegative(negatives)
    sorted_positives = sort_nonnegative(positives)

    return [-x for x in reversed(sorted_negatives)] + sorted_positives


def shell_sort(items):
    data = items.copy()
    gap = len(data) // 2

    while gap > 0:
        for i in range(gap, len(data)):
            temp = data[i]
            j = i

            while j >= gap and data[j - gap] > temp:
                data[j] = data[j - gap]
                j -= gap

            data[j] = temp

        gap //= 2

    return data


def bucket_sort(items):
    if not items:
        return []

    minimum = min(items)
    maximum = max(items)

    if minimum == maximum:
        return items.copy()

    bucket_count = 10
    bucket_size = max(1, (maximum - minimum) // bucket_count + 1)
    buckets = [[] for _ in range(bucket_count)]

    for number in items:
        index = min((number - minimum) // bucket_size, bucket_count - 1)
        buckets[index].append(number)

    result = []

    for bucket in buckets:
        result.extend(insertion_sort(bucket))

    return result


SORT_ALGORITHMS = {
    "1": ("Bubble Sort", bubble_sort),
    "2": ("Selection Sort", selection_sort),
    "3": ("Insertion Sort", insertion_sort),
    "4": ("Merge Sort", merge_sort),
    "5": ("Quick Sort", quick_sort),
    "6": ("Heap Sort", heap_sort),
    "7": ("Counting Sort", counting_sort),
    "8": ("Radix Sort", radix_sort),
    "9": ("Shell Sort", shell_sort),
    "10": ("Bucket Sort", bucket_sort),
}
