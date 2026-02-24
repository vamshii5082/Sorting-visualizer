# algorithms/hybrid.py

import time
import random
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

# ------------------ TimSort (Merge + Insertion hybrid) ------------------
def tim_sort(arr, visualize=None, speed=50):
    min_run = 32
    n = len(arr)

    # Insertion sort for small chunks
    for start in range(0, n, min_run):
        end = min(start + min_run - 1, n - 1)
        insertion_sort(arr, start, end, visualize, speed)

    size = min_run
    while size < n:
        for left in range(0, n, 2*size):
            mid = min(n - 1, left + size - 1)
            right = min((left + 2*size -1), n -1)
            if mid < right:
                merge(arr, left, mid, right, visualize, speed)
        size *= 2
    return arr

def insertion_sort(arr, left, right, visualize=None, speed=50):
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left:
            metrics.compare()
            if visualize: visualize(arr, [j, i])
            play_compare()
            time.sleep(speed / 1000)
            if arr[j] > key:
                arr[j+1] = arr[j]
                metrics.swap()
                play_swap()
                j -= 1
            else:
                break
        arr[j+1] = key
    return arr

def merge(arr, l, m, r, visualize=None, speed=50):
    L = arr[l:m+1]
    R = arr[m+1:r+1]
    i = j = 0
    k = l
    while i < len(L) and j < len(R):
        metrics.compare()
        if visualize: visualize(arr, [k])
        play_compare()
        time.sleep(speed / 1000)
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        metrics.swap()
        play_swap()
        k += 1
    while i < len(L):
        arr[k] = L[i]
        i += 1
        k += 1
    while j < len(R):
        arr[k] = R[j]
        j += 1
        k += 1

# ------------------ IntroSort (Quick + Heap hybrid) ------------------
def intro_sort(arr, visualize=None, speed=50):
    import math
    max_depth = 2 * math.floor(math.log2(len(arr)))
    def _intro_sort(a, start, end, depth_limit):
        if end - start <= 16:
            insertion_sort(a, start, end, visualize, speed)
        elif depth_limit == 0:
            heap_sort_sub(a, start, end, visualize, speed)
        else:
            p = partition(a, start, end, visualize, speed)
            _intro_sort(a, start, p-1, depth_limit-1)
            _intro_sort(a, p+1, end, depth_limit-1)
    def partition(a, low, high, visualize=None, speed=50):
        pivot = a[high]
        i = low -1
        for j in range(low, high):
            metrics.compare()
            if visualize: visualize(a, [j, high])
            play_compare()
            time.sleep(speed / 1000)
            if a[j] <= pivot:
                i +=1
                a[i], a[j] = a[j], a[i]
                metrics.swap()
                play_swap()
                if visualize: visualize(a, [i, j])
        a[i+1], a[high] = a[high], a[i+1]
        metrics.swap()
        play_swap()
        return i+1
    def heap_sort_sub(a, start, end, visualize=None, speed=50):
        n = end - start + 1
        def heapify(a, n, i):
            largest = i
            l = 2*(i-start)+1 + start
            r = 2*(i-start)+2 + start
            if l <= end:
                metrics.compare()
                if a[l] > a[largest]:
                    largest = l
            if r <= end:
                metrics.compare()
                if a[r] > a[largest]:
                    largest = r
            if largest != i:
                a[i], a[largest] = a[largest], a[i]
                metrics.swap()
                play_swap()
                if visualize: visualize(a, [i, largest])
                heapify(a, n, largest)
        for i in range(start + n//2 -1, start-1, -1):
            heapify(a, n, i)
        for i in range(end, start, -1):
            a[start], a[i] = a[i], a[start]
            metrics.swap()
            play_swap()
            if visualize: visualize(a, [start, i])
            heapify(a, i-start, start)
    _intro_sort(arr, 0, len(arr)-1, max_depth)
    return arr

# ------------------ Block Sort ------------------
def block_sort(arr, visualize=None, speed=50):
    # Simple variant using merge of blocks
    n = len(arr)
    block_size = int(n**0.5)
    for i in range(0, n, block_size):
        insertion_sort(arr, i, min(i+block_size-1, n-1), visualize, speed)
    size = block_size
    while size < n:
        for left in range(0, n, 2*size):
            mid = min(n-1, left+size-1)
            right = min(left+2*size-1, n-1)
            if mid < right:
                merge(arr, left, mid, right, visualize, speed)
        size *= 2
    return arr

# ------------------ Grail Sort (Simplified) ------------------
def grail_sort(arr, visualize=None, speed=50):
    # Use TimSort as approximation for demonstration
    return tim_sort(arr, visualize, speed)

# ------------------ Spreadsort (Simplified) ------------------
def spread_sort(arr, visualize=None, speed=50):
    # Approximate using Radix LSD
    from algorithms.linear import radix_sort_lsd
    return radix_sort_lsd(arr, visualize, speed)

# ------------------ WikiSort (Simplified) ------------------
def wiki_sort(arr, visualize=None, speed=50):
    # Approximate using Merge Sort
    from algorithms.comparison import merge_sort
    return merge_sort(arr, visualize, speed)

# ------------------ Optimized Merge Sort ------------------
def optimized_merge_sort(arr, visualize=None, speed=50):
    # Use TimSort variant
    return tim_sort(arr, visualize, speed)

# ------------------ Adaptive Merge Sort ------------------
def adaptive_merge_sort(arr, visualize=None, speed=50):
    # Merge sort with natural runs
    n = len(arr)
    runs = []
    i = 0
    while i < n:
        start = i
        i += 1
        while i < n and arr[i-1] <= arr[i]:
            i += 1
        runs.append((start, i-1))
    while len(runs) > 1:
        new_runs = []
        for j in range(0, len(runs)-1, 2):
            l1, r1 = runs[j]
            l2, r2 = runs[j+1]
            merge(arr, l1, r1, r2, visualize, speed)
            new_runs.append((l1, r2))
        if len(runs) % 2:
            new_runs.append(runs[-1])
        runs = new_runs
    return arr

# ------------------ Pattern-Defeating Quick Sort (PDQSort) ------------------
def pdq_sort(arr, visualize=None, speed=50):
    # Approximate using IntroSort
    return intro_sort(arr, visualize, speed)

# ------------------ Library Sort ------------------
def library_sort(arr, visualize=None, speed=50):
    # Approximate using Python built-in sort for demonstration
    arr.sort()
    if visualize:
        visualize(arr)
    return arr