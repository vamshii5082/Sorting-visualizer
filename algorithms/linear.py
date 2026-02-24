# algorithms/linear.py

import time
from utils import Metrics
from sound import play_compare, play_swap
import random

metrics = Metrics()


# ------------------ Counting Sort ------------------
def counting_sort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    max_val = max(arr)
    min_val = min(arr)
    range_val = max_val - min_val + 1
    count = [0] * range_val
    output = [0] * len(arr)

    for i in arr:
        count[i - min_val] += 1
        metrics.swap()
        if visualize: visualize(arr)
        time.sleep(speed / 1000)

    for i in range(1, len(count)):
        count[i] += count[i - 1]
        metrics.compare()
        if visualize: visualize(arr)
        time.sleep(speed / 1000)

    for i in reversed(arr):
        output[count[i - min_val] - 1] = i
        count[i - min_val] -= 1
        metrics.swap()
        if visualize: visualize(output)
        play_swap()
        time.sleep(speed / 1000)

    for i in range(len(arr)):
        arr[i] = output[i]
        if visualize: visualize(arr)
        time.sleep(speed / 1000)
    return arr


# ------------------ Bucket Sort ------------------
def bucket_sort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    bucket_count = len(arr)
    buckets = [[] for _ in range(bucket_count)]
    min_val = min(arr)
    max_val = max(arr)

    for num in arr:
        index = int((num - min_val) / (max_val - min_val + 1) * bucket_count)
        buckets[index].append(num)
        metrics.swap()
        if visualize: visualize(arr)
        time.sleep(speed / 1000)

    idx = 0
    for bucket in buckets:
        bucket.sort()
        for num in bucket:
            arr[idx] = num
            idx += 1
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
    return arr


# ------------------ Radix Sort (LSD) ------------------
def radix_sort_lsd(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        count = [0] * 10
        output = [0] * len(arr)
        for i in arr:
            index = (i // exp) % 10
            count[index] += 1
            metrics.swap()
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        for i in range(1, 10):
            count[i] += count[i - 1]
            metrics.compare()
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        for i in reversed(arr):
            index = (i // exp) % 10
            output[count[index] - 1] = i
            count[index] -= 1
            metrics.swap()
            if visualize: visualize(output)
            play_swap()
            time.sleep(speed / 1000)
        for i in range(len(arr)):
            arr[i] = output[i]
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        exp *= 10
    return arr


# ------------------ Radix Sort (MSD) ------------------
def radix_sort_msd(arr, visualize=None, speed=50):
    def sort(arr, exp):
        if len(arr) <= 1 or exp == 0:
            return arr
        buckets = [[] for _ in range(10)]
        for num in arr:
            index = (num // exp) % 10
            buckets[index].append(num)
            metrics.swap()
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        result = []
        for bucket in buckets:
            result.extend(sort(bucket, exp // 10))
        return result

    max_val = max(arr) if arr else 0
    exp = 1
    while max_val // exp >= 10:
        exp *= 10
    arr[:] = sort(arr, exp)
    return arr


# ------------------ American Flag Sort ------------------
def american_flag_sort(arr, visualize=None, speed=50):
    def sort_helper(a, d):
        if len(a) <= 1:
            return a
        buckets = [[] for _ in range(256)]
        for num in a:
            index = (num >> (8 * d)) & 0xff
            buckets[index].append(num)
            metrics.swap()
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        result = []
        for bucket in buckets:
            result.extend(sort_helper(bucket, d - 1))
        return result

    if not arr: return arr
    max_val = max(arr)
    digits = 0
    while max_val >> (8 * digits):
        digits += 1
    arr[:] = sort_helper(arr, digits - 1)
    return arr


# ------------------ Flashsort ------------------
def flashsort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    n = len(arr)
    m = int(0.43 * n)
    min_val = min(arr)
    max_val = max(arr)
    if min_val == max_val:
        return arr
    L = [0] * m
    c1 = (m - 1) / (max_val - min_val)
    for num in arr:
        k = int(c1 * (num - min_val))
        L[k] += 1
        metrics.swap()
        if visualize: visualize(arr)
        time.sleep(speed / 1000)
    for i in range(1, m):
        L[i] += L[i - 1]
    arr_copy = arr[:]
    for num in arr_copy:
        k = int(c1 * (num - min_val))
        L[k] -= 1
        arr[L[k]] = num
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr


# ------------------ Pigeonhole Sort ------------------
def pigeonhole_sort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    min_val = min(arr)
    max_val = max(arr)
    size = max_val - min_val + 1
    holes = [0] * size
    for x in arr:
        holes[x - min_val] += 1
        metrics.swap()
        if visualize: visualize(arr)
        time.sleep(speed / 1000)
    i = 0
    for count in range(size):
        while holes[count] > 0:
            arr[i] = count + min_val
            holes[count] -= 1
            i += 1
            metrics.swap()
            if visualize: visualize(arr)
            play_swap()
            time.sleep(speed / 1000)
    return arr


# ------------------ Bead Sort (Gravity Sort) ------------------
def bead_sort(arr, visualize=None, speed=50):
    if any(i < 0 for i in arr):
        raise ValueError("Bead sort only works with non-negative integers")
    max_val = max(arr) if arr else 0
    beads = [[1 if j < num else 0 for j in range(max_val)] for num in arr]
    for j in range(max_val):
        sum_ = sum(beads[i][j] for i in range(len(arr)))
        for i in range(len(arr)):
            beads[i][j] = 1 if i >= len(arr) - sum_ else 0
            metrics.swap()
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
    for i in range(len(arr)):
        arr[i] = sum(beads[i])
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr


# ------------------ Postman Sort (Zip Code Sort) ------------------
def postman_sort(arr, visualize=None, speed=50):
    # Alias for Radix Sort
    return radix_sort_lsd(arr, visualize, speed)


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
        # merge sublist into result
        result.extend(sublist)
        if visualize: visualize(result)
        time.sleep(speed / 1000)
    arr[:] = result
    return arr


# ------------------ Address Calculation Sort ------------------
def address_calculation_sort(arr, visualize=None, speed=50):
    # Similar to Counting Sort
    return counting_sort(arr, visualize, speed)


# ------------------ Bin Sort ------------------
def bin_sort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    min_val = min(arr)
    max_val = max(arr)
    bin_count = len(arr)
    bins = [[] for _ in range(bin_count)]
    for num in arr:
        index = int((num - min_val) / (max_val - min_val + 1) * bin_count)
        bins[index].append(num)
        metrics.swap()
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = [num for b in bins for num in sorted(b)]
    return arr