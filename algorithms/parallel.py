# algorithms/parallel.py

import time
import random
from utils import Metrics

metrics = Metrics()

# ------------------ Bitonic Sort (Parallel Simulation) ------------------
def bitonic_sort_parallel(arr, visualize=None, speed=50):
    """Bitonic Sort simulated in parallel (educational, not real parallel threads)."""
    def compare_and_swap(i, j, direction):
        metrics.compare()
        if (direction and arr[i] > arr[j]) or (not direction and arr[i] < arr[j]):
            arr[i], arr[j] = arr[j], arr[i]
            metrics.swap()
            if visualize: visualize(arr, [i, j])
            time.sleep(speed / 1000)

    def bitonic_merge(low, cnt, direction):
        if cnt > 1:
            k = cnt // 2
            for i in range(low, low + k):
                compare_and_swap(i, i + k, direction)
            bitonic_merge(low, k, direction)
            bitonic_merge(low + k, k, direction)

    def bitonic_sort_rec(low, cnt, direction):
        if cnt > 1:
            k = cnt // 2
            bitonic_sort_rec(low, k, True)
            bitonic_sort_rec(low + k, cnt - k, False)
            bitonic_merge(low, cnt, direction)

    bitonic_sort_rec(0, len(arr), True)
    return arr

# ------------------ Odd-Even Transposition Sort ------------------
def odd_even_transposition_sort(arr, visualize=None, speed=50):
    n = len(arr)
    is_sorted = False
    while not is_sorted:
        is_sorted = True
        # Odd indexed phase
        for i in range(1, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                is_sorted = False
                if visualize: visualize(arr, [i, i+1])
                time.sleep(speed / 1000)
        # Even indexed phase
        for i in range(0, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                is_sorted = False
                if visualize: visualize(arr, [i, i+1])
                time.sleep(speed / 1000)
    return arr

# ------------------ Hypercube Sort (Parallel Simulation) ------------------
def hypercube_sort(arr, visualize=None, speed=50):
    """Hypercube sort simulation using bitwise comparisons."""
    n = len(arr)
    if n < 2:
        return arr

    d = n.bit_length()  # dimensions
    for k in range(d):
        for i in range(n):
            j = i ^ (1 << k)
            if j > i and j < n:
                metrics.compare()
                if arr[i] > arr[j]:
                    arr[i], arr[j] = arr[j], arr[i]
                    metrics.swap()
                    if visualize: visualize(arr, [i, j])
                    time.sleep(speed / 1000)
    return arr

# ------------------ Sample Sort (Parallel Simulation) ------------------
def sample_sort(arr, visualize=None, speed=50):
    """Simplified educational Sample Sort (not fully parallel)."""
    n = len(arr)
    if n <= 1:
        return arr
    num_samples = max(1, n // 5)
    samples = sorted(random.sample(arr, num_samples))
    buckets = [[] for _ in range(num_samples + 1)]

    # Assign elements to buckets
    for val in arr:
        metrics.compare()
        placed = False
        for i, s in enumerate(samples):
            if val <= s:
                buckets[i].append(val)
                placed = True
                break
        if not placed:
            buckets[-1].append(val)

    # Sort each bucket (using insertion sort for simplicity)
    sorted_arr = []
    for b in buckets:
        for i in range(1, len(b)):
            key = b[i]
            j = i - 1
            while j >= 0 and b[j] > key:
                metrics.compare()
                b[j+1] = b[j]
                metrics.swap()
                if visualize: visualize(sorted_arr + b, [j, j+1])
                j -= 1
                time.sleep(speed / 1000)
            b[j+1] = key
        sorted_arr.extend(b)
        if visualize: visualize(sorted_arr, [])
        time.sleep(speed / 1000)

    arr[:] = sorted_arr
    return arr

# ------------------ Parallel Merge Sort ------------------
def parallel_merge_sort(arr, visualize=None, speed=50):
    """Simplified parallel merge sort simulation (educational)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # Recursively sort
    parallel_merge_sort(left, visualize, speed)
    parallel_merge_sort(right, visualize, speed)

    # Merge
    i = j = k = 0
    while i < len(left) and j < len(right):
        metrics.compare()
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        metrics.swap()
        if visualize: visualize(arr, [k])
        k += 1
        time.sleep(speed / 1000)

    while i < len(left):
        arr[k] = left[i]
        metrics.swap()
        if visualize: visualize(arr, [k])
        i += 1
        k += 1
        time.sleep(speed / 1000)

    while j < len(right):
        arr[k] = right[j]
        metrics.swap()
        if visualize: visualize(arr, [k])
        j += 1
        k += 1
        time.sleep(speed / 1000)

    return arr


# ------------------ Parallel Quick Sort ------------------
def parallel_quick_sort(arr, visualize=None, speed=50):
    """Parallel quick sort simulation (educational)."""
    def _pqs(low, high):
        if low < high:
            pivot = arr[high]
            i = low - 1
            for j in range(low, high):
                metrics.compare()
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    metrics.swap()
                    if visualize: visualize(arr, [i, j])
                    time.sleep(speed / 1000)
            arr[i+1], arr[high] = arr[high], arr[i+1]
            metrics.swap()
            if visualize: visualize(arr, [i+1, high])
            time.sleep(speed / 1000)
            pi = i + 1
            _pqs(low, pi-1)
            _pqs(pi+1, high)

    _pqs(0, len(arr)-1)
    return arr


# ------------------ Radix Sort (Parallel Simulation) ------------------
def radix_sort_parallel(arr, visualize=None, speed=50):
    """Simplified LSD Radix Sort with simulated parallelism."""
    if len(arr) == 0:
        return arr

    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        output = [0] * len(arr)
        count = [0] * 10

        for i in arr:
            index = (i // exp) % 10
            count[index] += 1

        for i in range(1, 10):
            count[i] += count[i-1]

        for i in reversed(range(len(arr))):
            index = (arr[i] // exp) % 10
            output[count[index]-1] = arr[i]
            count[index] -= 1
            if visualize: visualize(output, [i])
            time.sleep(speed / 1000)

        arr[:] = output[:]
        exp *= 10

    return arr


# ------------------ Bucket Sort (Parallel Simulation) ------------------
def bucket_sort_parallel(arr, visualize=None, speed=50):
    n = len(arr)
    if n <= 1:
        return arr

    min_val, max_val = min(arr), max(arr)
    bucket_count = max(1, n // 5)
    buckets = [[] for _ in range(bucket_count)]

    # Assign elements to buckets
    for val in arr:
        idx = min(bucket_count - 1, (val - min_val) * bucket_count // (max_val - min_val + 1))
        buckets[idx].append(val)
        if visualize: visualize(arr, [arr.index(val)])
        time.sleep(speed / 1000)

    # Sort each bucket (using insertion sort)
    sorted_arr = []
    for b in buckets:
        for i in range(1, len(b)):
            key = b[i]
            j = i - 1
            while j >= 0 and b[j] > key:
                metrics.compare()
                b[j+1] = b[j]
                metrics.swap()
                if visualize: visualize(sorted_arr + b, [j, j+1])
                j -= 1
                time.sleep(speed / 1000)
            b[j+1] = key
        sorted_arr.extend(b)
        if visualize: visualize(sorted_arr, [])
        time.sleep(speed / 1000)

    arr[:] = sorted_arr
    return arr


# ------------------ Shell Sort (Parallel Simulation) ------------------
def shell_sort_parallel(arr, visualize=None, speed=50):
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                metrics.compare()
                arr[j] = arr[j - gap]
                metrics.swap()
                if visualize: visualize(arr, [j, j-gap])
                j -= gap
                time.sleep(speed / 1000)
            arr[j] = temp
            if visualize: visualize(arr, [j])
        gap //= 2
    return arr

