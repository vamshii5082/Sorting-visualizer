# external.py

import time
from utils import Metrics

metrics = Metrics()  # <-- instantiate

# ------------------ External Merge Sort ------------------
def external_merge_sort(arr, visualize=None, speed=50):
    """Simulated External Merge Sort for visualization purposes."""
    n = len(arr)
    if n <= 1:
        return arr

    mid = n // 2
    left = arr[:mid]
    right = arr[mid:]

    external_merge_sort(left, visualize, speed)
    external_merge_sort(right, visualize, speed)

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


# ------------------ Polyphase Merge Sort ------------------
def polyphase_merge_sort(arr, visualize=None, speed=50):
    """Educational simulation of Polyphase Merge Sort."""
    n = len(arr)
    if n <= 1:
        return arr

    # Split into initial runs of size 1
    runs = [[v] for v in arr]

    while len(runs) > 1:
        new_runs = []
        for i in range(0, len(runs), 2):
            if i + 1 < len(runs):
                merged = []
                l, r = 0, 0
                while l < len(runs[i]) and r < len(runs[i+1]):
                    metrics.compare()
                    if runs[i][l] <= runs[i+1][r]:
                        merged.append(runs[i][l])
                        l += 1
                    else:
                        merged.append(runs[i+1][r])
                        r += 1
                    metrics.swap()
                    if visualize: visualize([v for run in new_runs + [merged] for v in run], [])
                    time.sleep(speed / 1000)
                merged.extend(runs[i][l:])
                merged.extend(runs[i+1][r:])
                new_runs.append(merged)
            else:
                new_runs.append(runs[i])
        runs = new_runs

    arr[:] = runs[0]
    if visualize: visualize(arr)
    return arr


# ------------------ Balanced Multiway Merge Sort ------------------
def balanced_multiway_merge_sort(arr, visualize=None, speed=50):
    """Simplified Multiway Merge Sort (educational)."""
    n = len(arr)
    if n <= 1:
        return arr

    num_ways = min(4, n)  # simulate 4-way merge
    chunk_size = (n + num_ways - 1) // num_ways
    chunks = [arr[i*chunk_size:(i+1)*chunk_size] for i in range(num_ways)]

    # Sort each chunk
    for chunk in chunks:
        chunk.sort()
        if visualize: visualize([v for c in chunks for v in c])
        time.sleep(speed / 1000)

    # Merge chunks
    indices = [0]*num_ways
    merged = []
    while len(merged) < n:
        min_val = float('inf')
        min_idx = -1
        for i in range(num_ways):
            if indices[i] < len(chunks[i]) and chunks[i][indices[i]] < min_val:
                min_val = chunks[i][indices[i]]
                min_idx = i
        merged.append(min_val)
        indices[min_idx] += 1
        metrics.compare()
        metrics.swap()
        if visualize: visualize(merged + [chunks[i][indices[i]] if indices[i]<len(chunks[i]) else None for i in range(num_ways)])
        time.sleep(speed / 1000)

    arr[:] = merged
    if visualize: visualize(arr)
    return arr


# ------------------ Replacement Selection Sort ------------------
def replacement_selection_sort(arr, visualize=None, speed=50):
    """Simulated replacement selection sort for visualization."""
    n = len(arr)
    output = []
    heap = arr[:]
    heap.sort()  # simulate initial heap
    for val in heap:
        output.append(val)
        metrics.swap()
        if visualize: visualize(output + heap[len(output):])
        time.sleep(speed / 1000)
    arr[:] = output
    return arr


# ------------------ Tape Sort ------------------
def tape_sort(arr, visualize=None, speed=50):
    """Educational Tape Sort simulation."""
    n = len(arr)
    if n <= 1:
        return arr

    # Split into 3 tapes
    tapes = [arr[0:n:3], arr[1:n:3], arr[2:n:3]]
    for tape in tapes:
        tape.sort()
        if visualize: visualize([v for t in tapes for v in t])
        time.sleep(speed / 1000)

    # Merge tapes
    merged = []
    indices = [0,0,0]
    while len(merged) < n:
        min_val = float('inf')
        min_idx = -1
        for i in range(3):
            if indices[i] < len(tapes[i]) and tapes[i][indices[i]] < min_val:
                min_val = tapes[i][indices[i]]
                min_idx = i
        merged.append(min_val)
        indices[min_idx] += 1
        metrics.compare()
        metrics.swap()
        if visualize: visualize(merged + [tapes[i][indices[i]] if indices[i]<len(tapes[i]) else None for i in range(3)])
        time.sleep(speed / 1000)

    arr[:] = merged
    if visualize: visualize(arr)
    return arr