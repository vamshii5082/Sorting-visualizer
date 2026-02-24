# algorithms/niche.py

import time
import random
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

MAX_SAFE_SIZE = 10  # Limit extremely slow algorithms

# ------------------ Bogo Sort ------------------
def bogo_sort(arr, visualize=None, speed=50):
    n = len(arr)
    if n > MAX_SAFE_SIZE:
        raise ValueError("Bogo Sort is too slow for arrays > 10 elements!")
    while not is_sorted(arr):
        random.shuffle(arr)
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr

def is_sorted(arr):
    for i in range(len(arr)-1):
        metrics.compare()
        if arr[i] > arr[i+1]:
            return False
    return True

# ------------------ Bogobogosort ------------------
def bogobogo_sort(arr, visualize=None, speed=50):
    n = len(arr)
    if n > MAX_SAFE_SIZE:
        raise ValueError("Bogobogosort is too slow for arrays > 8 elements!")
    while not is_sorted(arr):
        for i in range(1, len(arr)+1):
            sub = arr[:i]
            while not is_sorted(sub):
                random.shuffle(sub)
                metrics.swap()
                if visualize: visualize(arr)
                play_swap()
                time.sleep(speed / 1000)
            arr[:i] = sub
    return arr

# ------------------ Sleep Sort ------------------
def sleep_sort(arr, visualize=None, speed=50):
    import threading
    n = len(arr)
    if n > MAX_SAFE_SIZE:
        raise ValueError("Sleep Sort is too slow for arrays > 10 elements!")
    result = []
    def add_number(x):
        time.sleep(x * 0.01)  # scale down time for safety
        result.append(x)
        metrics.swap()
        if visualize: visualize(result)
        play_swap()
    threads = [threading.Thread(target=add_number, args=(x,)) for x in arr]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    arr[:] = result
    return arr

# ------------------ Stooge Sort ------------------
def stooge_sort(arr, visualize=None, speed=50):
    def _stooge(arr, l, h):
        if l >= h: return
        metrics.compare()
        if arr[l] > arr[h]:
            arr[l], arr[h] = arr[h], arr[l]
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
        if h-l+1 > 2:
            t = (h-l+1)//3
            _stooge(arr, l, h-t)
            _stooge(arr, l+t, h)
            _stooge(arr, l, h-t)
    _stooge(arr, 0, len(arr)-1)
    return arr

# ------------------ Slow Sort ------------------
def slow_sort(arr, visualize=None, speed=50):
    def _slow(arr, l, h):
        if l >= h: return
        m = (l+h)//2
        _slow(arr, l, m)
        _slow(arr, m+1, h)
        metrics.compare()
        if arr[m] > arr[h]:
            arr[m], arr[h] = arr[h], arr[m]
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
        _slow(arr, l, h-1)
    _slow(arr, 0, len(arr)-1)
    return arr

# ------------------ Pancake Sort ------------------
def pancake_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for curr_size in range(n, 1, -1):
        max_idx = arr.index(max(arr[:curr_size]))
        if max_idx != curr_size-1:
            arr[:max_idx+1] = reversed(arr[:max_idx+1])
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
            arr[:curr_size] = reversed(arr[:curr_size])
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
    return arr

# ------------------ Burn Sort ------------------
def burn_sort(arr, visualize=None, speed=50):
    # Approximate: do repeated swaps like bubble variant
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            metrics.compare()
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                metrics.swap()
                if visualize: visualize(arr)
                play_swap()
                time.sleep(speed / 1000)
    return arr

# ------------------ Circle Sort ------------------
def circle_sort(arr, visualize=None, speed=50):
    def _circle(arr, low, high):
        if low == high:
            return 0
        swaps = 0
        i = low
        j = high
        while i < j:
            metrics.compare()
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
                swaps +=1
                metrics.swap()
                if visualize: visualize(arr)
                play_swap()
                time.sleep(speed / 1000)
            i += 1
            j -= 1
        if i == j:
            metrics.compare()
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
                swaps +=1
                metrics.swap()
                if visualize: visualize(arr)
                play_swap()
                time.sleep(speed / 1000)
        mid = (high - low)//2
        swaps += _circle(arr, low, low+mid)
        swaps += _circle(arr, low+mid+1, high)
        return swaps
    _circle(arr, 0, len(arr)-1)
    return arr

# ------------------ Bitonic Sort ------------------
def bitonic_sort(arr, visualize=None, speed=50):
    def comp_and_swap(a, i, j, direction):
        metrics.compare()
        if (direction == 1 and a[i] > a[j]) or (direction == 0 and a[i] < a[j]):
            a[i], a[j] = a[j], a[i]
            metrics.swap()
            if visualize: visualize(a)
            play_swap()
            time.sleep(speed / 1000)
    def bitonic_merge(a, low, cnt, direction):
        if cnt > 1:
            k = cnt // 2
            for i in range(low, low+k):
                comp_and_swap(a, i, i+k, direction)
            bitonic_merge(a, low, k, direction)
            bitonic_merge(a, low+k, k, direction)
    def _bitonic_sort(a, low, cnt, direction):
        if cnt > 1:
            k = cnt//2
            _bitonic_sort(a, low, k, 1)
            _bitonic_sort(a, low+k, k, 0)
            bitonic_merge(a, low, cnt, direction)
    _bitonic_sort(arr, 0, len(arr), 1)
    return arr

# ------------------ Batcher’s Odd-Even Merge Sort ------------------
def batcher_odd_even_sort(arr, visualize=None, speed=50):
    def compare_and_swap(a, i, j):
        metrics.compare()
        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]
            metrics.swap()
            if visualize: visualize(a)
            play_swap()
            time.sleep(speed / 1000)
    def oddeven_merge(a, lo, n, r):
        step = r*2
        if step < n:
            oddeven_merge(a, lo, n, step)
            oddeven_merge(a, lo+r, n, step)
            for i in range(lo+r, lo+n-r, step):
                compare_and_swap(a, i, i+r)
    def oddeven_merge_sort(a, lo, n):
        if n > 1:
            m = n//2
            oddeven_merge_sort(a, lo, m)
            oddeven_merge_sort(a, lo+m, n-m)
            oddeven_merge(a, lo, n, 1)
    oddeven_merge_sort(arr, 0, len(arr))
    return arr

# ------------------ Strand Sort ------------------
def strand_sort(arr, visualize=None, speed=50):
    result = []
    while arr:
        sublist = [arr.pop(0)]
        i = 0
        while i < len(arr):
            metrics.compare()
            if arr[i] > sublist[-1]:
                sublist.append(arr.pop(i))
                metrics.swap()
                if visualize: visualize(arr)
                play_swap()
                time.sleep(speed / 1000)
            else:
                i += 1
        result.extend(sublist)
        if visualize: visualize(result)
        time.sleep(speed / 1000)
    arr[:] = result
    return arr

# ------------------ Cocktail Shaker Sort ------------------
def cocktail_shaker_sort(arr, visualize=None, speed=50):
    n = len(arr)
    swapped = True
    start = 0
    end = n - 1
    while swapped:
        swapped = False
        for i in range(start, end):
            metrics.compare()
            if visualize: visualize(arr, [i, i+1])
            play_compare()
            time.sleep(speed / 1000)
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                play_swap()
                swapped = True
        if not swapped:
            break
        swapped = False
        end -= 1
        for i in range(end-1, start-1, -1):
            metrics.compare()
            if visualize: visualize(arr, [i, i+1])
            play_compare()
            time.sleep(speed / 1000)
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                play_swap()
                swapped = True
        start += 1
    return arr