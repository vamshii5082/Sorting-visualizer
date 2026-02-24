# algorithms/self_organizing.py

import time
import heapq
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

# ------------------ Insertion Sort (Online) ------------------
def insertion_sort_online(arr, visualize=None, speed=50):
    sorted_arr = []
    for idx, value in enumerate(arr):
        i = len(sorted_arr) - 1
        while i >= 0:
            metrics.compare()
            if visualize: visualize(sorted_arr + [value])
            play_compare()
            time.sleep(speed / 1000)
            if sorted_arr[i] > value:
                if i+1 < len(sorted_arr):
                    sorted_arr[i+1] = sorted_arr[i]
                i -= 1
            else:
                break
        sorted_arr.insert(i+1, value)
        metrics.swap()
        play_swap()
        if visualize: visualize(sorted_arr)
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr

# ------------------ Online Merge Sort ------------------
def online_merge_sort(arr, visualize=None, speed=50):
    sorted_arr = []
    for value in arr:
        sorted_arr.append(value)
        # Insert into correct position (merge)
        sorted_arr = insertion_sort_online(sorted_arr, visualize, speed)
    arr[:] = sorted_arr
    return arr

# ------------------ Online Quick Sort ------------------
def online_quick_sort(arr, visualize=None, speed=50):
    sorted_arr = []
    for value in arr:
        less = [x for x in sorted_arr if x < value]
        equal = [x for x in sorted_arr if x == value]
        greater = [x for x in sorted_arr if x > value]
        sorted_arr = less + [value] + equal + greater
        metrics.swap()
        if visualize: visualize(sorted_arr)
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr

# ------------------ Online Heap Sort ------------------
def online_heap_sort(arr, visualize=None, speed=50):
    heap = []
    sorted_arr = []
    for value in arr:
        heapq.heappush(heap, value)
        metrics.swap()
        if visualize: visualize(heap + sorted_arr)
        play_swap()
        time.sleep(speed / 1000)
    while heap:
        sorted_arr.append(heapq.heappop(heap))
        metrics.swap()
        if visualize: visualize(heap + sorted_arr)
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr