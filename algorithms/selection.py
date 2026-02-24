# algorithms/selection.py

import time
import random
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

# ------------------ Tournament Sort ------------------
def tournament_sort(arr, visualize=None, speed=50):
    def build_tournament(a):
        n = len(a)
        tree = [0]*(2*n)
        for i in range(n):
            tree[n+i] = a[i]
        for i in range(n-1, 0, -1):
            metrics.compare()
            tree[i] = min(tree[2*i], tree[2*i+1])
        return tree

    n = len(arr)
    result = []
    a = arr.copy()
    for _ in range(n):
        tree = build_tournament(a)
        winner = tree[1]
        result.append(winner)
        a.remove(winner)
        metrics.swap()
        if visualize: visualize(result + a)
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = result
    return arr

# ------------------ Cycle Sort ------------------
def cycle_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for cycle_start in range(0, n-1):
        item = arr[cycle_start]
        pos = cycle_start
        for i in range(cycle_start+1, n):
            metrics.compare()
            if arr[i] < item:
                pos += 1
        if pos == cycle_start:
            continue
        while item == arr[pos]:
            pos += 1
        arr[pos], item = item, arr[pos]
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
        while pos != cycle_start:
            pos = cycle_start
            for i in range(cycle_start+1, n):
                metrics.compare()
                if arr[i] < item:
                    pos += 1
            while item == arr[pos]:
                pos += 1
            arr[pos], item = item, arr[pos]
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
    return arr

# ------------------ Patience Sort ------------------
def patience_sort(arr, visualize=None, speed=50):
    import bisect
    piles = []
    for x in arr:
        i = bisect.bisect_left([pile[-1] for pile in piles], x)
        if i != len(piles):
            piles[i].append(x)
        else:
            piles.append([x])
        metrics.swap()
        if visualize: visualize([pile[-1] for pile in piles])
        play_swap()
        time.sleep(speed / 1000)
    result = []
    while piles:
        min_top = min(pile[-1] for pile in piles)
        for pile in piles:
            if pile[-1] == min_top:
                result.append(pile.pop())
        piles = [pile for pile in piles if pile]
        if visualize: visualize(result)
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = result
    return arr

# ------------------ Selection Sort Variant ------------------
def selection_sort_variant(arr, visualize=None, speed=50):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            metrics.compare()
            if arr[j] < arr[min_idx]:
                min_idx = j
            if visualize: visualize(arr, [i, j])
            play_compare()
            time.sleep(speed / 1000)
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr

# ------------------ Min-Max Sort ------------------
def min_max_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for i in range(n//2):
        min_idx = i
        max_idx = i
        for j in range(i, n-i):
            metrics.compare()
            if arr[j] < arr[min_idx]:
                min_idx = j
            if arr[j] > arr[max_idx]:
                max_idx = j
            if visualize: visualize(arr, [i, j])
            play_compare()
            time.sleep(speed / 1000)
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
        arr[n-i-1], arr[max_idx] = arr[max_idx], arr[n-i-1]
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr