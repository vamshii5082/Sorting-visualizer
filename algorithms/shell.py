# algorithms/shell.py

import time
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

# ------------------ Shell Sort (Original) ------------------
def shell_sort_original(arr, visualize=None, speed=50):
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
                play_swap()
                time.sleep(speed / 1000)
                j -= gap
            arr[j] = temp
            if visualize: visualize(arr, [j])
        gap //= 2
    return arr

# ------------------ Shell Sort (Hibbard Gap) ------------------
def shell_sort_hibbard(arr, visualize=None, speed=50):
    n = len(arr)
    k = 1
    gaps = []
    while (2**k -1) < n:
        gaps.insert(0, 2**k -1)
        k += 1
    for gap in gaps:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                metrics.compare()
                arr[j] = arr[j - gap]
                metrics.swap()
                if visualize: visualize(arr, [j, j-gap])
                play_swap()
                time.sleep(speed / 1000)
                j -= gap
            arr[j] = temp
            if visualize: visualize(arr, [j])
    return arr

# ------------------ Shell Sort (Sedgewick Gap) ------------------
def shell_sort_sedgewick(arr, visualize=None, speed=50):
    n = len(arr)
    gaps = []
    k = 0
    while True:
        gap = 9*(4**k - 2**k) + 1
        if gap > n:
            break
        gaps.insert(0, gap)
        k += 1
    for gap in gaps:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                metrics.compare()
                arr[j] = arr[j - gap]
                metrics.swap()
                if visualize: visualize(arr, [j, j-gap])
                play_swap()
                time.sleep(speed / 1000)
                j -= gap
            arr[j] = temp
            if visualize: visualize(arr, [j])
    return arr

# ------------------ Shell Sort (Knuth Gap) ------------------
def shell_sort_knuth(arr, visualize=None, speed=50):
    n = len(arr)
    gap = 1
    while gap < n//3:
        gap = gap*3 +1
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                metrics.compare()
                arr[j] = arr[j - gap]
                metrics.swap()
                if visualize: visualize(arr, [j, j-gap])
                play_swap()
                time.sleep(speed / 1000)
                j -= gap
            arr[j] = temp
            if visualize: visualize(arr, [j])
        gap //= 3
    return arr

# ------------------ Shell Sort (Tokuda Gap) ------------------
def shell_sort_tokuda(arr, visualize=None, speed=50):
    n = len(arr)
    gaps = []
    k = 0
    while True:
        gap = int((9*(9/4)**k - 4)/5)
        if gap > n:
            break
        gaps.insert(0, gap)
        k += 1
    for gap in gaps:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                metrics.compare()
                arr[j] = arr[j - gap]
                metrics.swap()
                if visualize: visualize(arr, [j, j-gap])
                play_swap()
                time.sleep(speed / 1000)
                j -= gap
            arr[j] = temp
            if visualize: visualize(arr, [j])
    return arr