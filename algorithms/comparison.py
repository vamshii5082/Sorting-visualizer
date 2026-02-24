# algorithms/comparison.py
import time
import random
import sound

# ---------------- Helper Class ----------------
class Metrics:
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

    def compare(self):
        self.comparisons += 1
        sound.play_compare()

    def swap(self):
        self.swaps += 1
        sound.play_swap()

metrics = Metrics()

# ------------------ Bubble Sort ------------------
def bubble_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            metrics.compare()
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                metrics.swap()
            if visualize: visualize(arr, [j, j+1])
            time.sleep(speed/1000)
    return arr

# ------------------ Optimized Bubble Sort ------------------
def optimized_bubble_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            metrics.compare()
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                metrics.swap()
                swapped = True
            if visualize: visualize(arr, [j, j+1])
            time.sleep(speed/1000)
        if not swapped:
            break
    return arr

# ------------------ Cocktail Shaker Sort ------------------
def cocktail_shaker_sort(arr, visualize=None, speed=50):
    n = len(arr)
    start = 0
    end = n-1
    swapped = True
    while swapped:
        swapped = False
        for i in range(start, end):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                swapped = True
            if visualize: visualize(arr, [i, i+1])
            time.sleep(speed/1000)
        if not swapped:
            break
        swapped = False
        end -= 1
        for i in range(end-1, start-1, -1):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                swapped = True
            if visualize: visualize(arr, [i, i+1])
            time.sleep(speed/1000)
        start += 1
    return arr

# ------------------ Comb Sort ------------------
def comb_sort(arr, visualize=None, speed=50):
    n = len(arr)
    gap = n
    shrink = 1.3
    sorted = False
    while not sorted:
        gap = int(gap/shrink)
        if gap <= 1:
            gap = 1
            sorted = True
        i = 0
        while i+gap < n:
            metrics.compare()
            if arr[i] > arr[i+gap]:
                arr[i], arr[i+gap] = arr[i+gap], arr[i]
                metrics.swap()
                sorted = False
            if visualize: visualize(arr, [i, i+gap])
            time.sleep(speed/1000)
            i += 1
    return arr

# ------------------ Gnome Sort ------------------
def gnome_sort(arr, visualize=None, speed=50):
    index = 0
    n = len(arr)
    while index < n:
        if index == 0:
            index += 1
        metrics.compare()
        if arr[index] >= arr[index-1]:
            index += 1
        else:
            arr[index], arr[index-1] = arr[index-1], arr[index]
            metrics.swap()
            if visualize: visualize(arr, [index, index-1])
            time.sleep(speed/1000)
            index -= 1
    return arr

# ------------------ Odd-Even Sort ------------------
def odd_even_sort(arr, visualize=None, speed=50):
    n = len(arr)
    sorted = False
    while not sorted:
        sorted = True
        for i in range(0, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                sorted = False
            if visualize: visualize(arr, [i, i+1])
            time.sleep(speed/1000)
        for i in range(1, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                sorted = False
            if visualize: visualize(arr, [i, i+1])
            time.sleep(speed/1000)
    return arr

# ------------------ Insertion Sort ------------------
def insertion_sort(arr, visualize=None, speed=50):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and arr[j] > key:
            metrics.compare()
            arr[j+1] = arr[j]
            metrics.swap()
            if visualize: visualize(arr, [j, j+1])
            time.sleep(speed/1000)
            j -= 1
        arr[j+1] = key
    return arr

# ------------------ Binary Insertion Sort ------------------
def binary_insertion_sort(arr, visualize=None, speed=50):
    for i in range(1, len(arr)):
        key = arr[i]
        left = 0
        right = i-1
        while left <= right:
            mid = (left+right)//2
            metrics.compare()
            if arr[mid] > key:
                right = mid-1
            else:
                left = mid+1
            if visualize: visualize(arr, [mid, i])
            time.sleep(speed/1000)
        j = i-1
        while j >= left:
            arr[j+1] = arr[j]
            metrics.swap()
            if visualize: visualize(arr, [j, j+1])
            time.sleep(speed/1000)
            j -= 1
        arr[left] = key
    return arr

# ------------------ Selection Sort ------------------
def selection_sort(arr, visualize=None, speed=50):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            metrics.compare()
            if arr[j] < arr[min_idx]:
                min_idx = j
            if visualize: visualize(arr, [min_idx, j])
            time.sleep(speed/1000)
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        metrics.swap()
        if visualize: visualize(arr, [i, min_idx])
        time.sleep(speed/1000)
    return arr

# ------------------ Heap Sort ------------------
def heap_sort(arr, visualize=None, speed=50):
    def heapify(n, i):
        largest = i
        l = 2*i + 1
        r = 2*i + 2
        if l < n:
            metrics.compare()
            if arr[l] > arr[largest]:
                largest = l
        if r < n:
            metrics.compare()
            if arr[r] > arr[largest]:
                largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            metrics.swap()
            if visualize: visualize(arr, [i, largest])
            time.sleep(speed/1000)
            heapify(n, largest)
    n = len(arr)
    for i in range(n//2-1, -1, -1):
        heapify(n, i)
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        metrics.swap()
        if visualize: visualize(arr, [0, i])
        time.sleep(speed/1000)
        heapify(i, 0)
    return arr

# ------------------ Merge Sort ------------------
def merge_sort(arr, visualize=None, speed=50):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid], visualize, speed)
    right = merge_sort(arr[mid:], visualize, speed)
    merged = []
    while left and right:
        metrics.compare()
        if left[0] <= right[0]:
            merged.append(left.pop(0))
        else:
            merged.append(right.pop(0))
        if visualize: visualize(merged + left + right)
        time.sleep(speed/1000)
    merged.extend(left)
    merged.extend(right)
    for i in range(len(merged)):
        arr[i] = merged[i]
        if visualize: visualize(arr, [i])
        time.sleep(speed/1000)
    return arr

# ------------------ Quick Sort ------------------
def quick_sort(arr, visualize=None, speed=50):
    def _quick_sort(low, high):
        if low < high:
            pi = partition(low, high)
            _quick_sort(low, pi-1)
            _quick_sort(pi+1, high)
    def partition(low, high):
        pivot = arr[high]
        i = low-1
        for j in range(low, high):
            metrics.compare()
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                metrics.swap()
            if visualize: visualize(arr, [i, j])
            time.sleep(speed/1000)
        arr[i+1], arr[high] = arr[high], arr[i+1]
        metrics.swap()
        if visualize: visualize(arr, [i+1, high])
        time.sleep(speed/1000)
        return i+1
    _quick_sort(0, len(arr)-1)
    return arr

# ------------------ Advanced Comparison-Based Sorts ------------------
import random
import time
from .comparison import insertion_sort, merge_sort, heap_sort, metrics

# ------------------ Randomized Quick Sort ------------------
def randomized_quick_sort(arr, visualize=None, speed=50):
    def _rqs(low, high):
        if low < high:
            pivot_idx = random.randint(low, high)
            arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
            metrics.swap()
            if visualize: visualize(arr, [pivot_idx, high])
            pi = partition(low, high)
            _rqs(low, pi-1)
            _rqs(pi+1, high)

    def partition(low, high):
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
        return i+1

    _rqs(0, len(arr)-1)
    return arr

# ------------------ 3-Way Quick Sort ------------------
def three_way_quick_sort(arr, visualize=None, speed=50):
    def _3way(low, high):
        if low >= high:
            return
        lt, i, gt = low, low + 1, high
        pivot = arr[low]
        while i <= gt:
            metrics.compare()
            if arr[i] < pivot:
                arr[lt], arr[i] = arr[i], arr[lt]
                metrics.swap()
                if visualize: visualize(arr, [lt, i])
                lt += 1
                i += 1
            elif arr[i] > pivot:
                arr[i], arr[gt] = arr[gt], arr[i]
                metrics.swap()
                if visualize: visualize(arr, [i, gt])
                gt -= 1
            else:
                i += 1
            time.sleep(speed / 1000)
        _3way(low, lt-1)
        _3way(gt+1, high)

    _3way(0, len(arr)-1)
    return arr

# ------------------ Dual-Pivot Quick Sort ------------------
def dual_pivot_quick_sort(arr, visualize=None, speed=50):
    def _dpqs(low, high):
        if low < high:
            if arr[low] > arr[high]:
                arr[low], arr[high] = arr[high], arr[low]
                metrics.swap()
                if visualize: visualize(arr, [low, high])
            lp, rp = low + 1, high - 1
            i = lp
            while i <= rp:
                metrics.compare()
                if arr[i] < arr[low]:
                    arr[i], arr[lp] = arr[lp], arr[i]
                    metrics.swap()
                    if visualize: visualize(arr, [i, lp])
                    lp += 1
                elif arr[i] > arr[high]:
                    arr[i], arr[rp] = arr[rp], arr[i]
                    metrics.swap()
                    if visualize: visualize(arr, [i, rp])
                    rp -= 1
                    i -= 1
                i += 1
                time.sleep(speed / 1000)
            arr[low], arr[lp-1] = arr[lp-1], arr[low]
            arr[high], arr[rp+1] = arr[rp+1], arr[high]
            metrics.swap()
            if visualize: visualize(arr, [low, lp-1, high, rp+1])
            _dpqs(low, lp-2)
            _dpqs(lp, rp)
            _dpqs(rp+2, high)

    _dpqs(0, len(arr)-1)
    return arr

# ------------------ IntroSort ------------------
def introsort(arr, visualize=None, speed=50):
    import math
    def _introsort(start, end, maxdepth):
        if end - start <= 16:
            insertion_sort(arr[start:end+1], visualize, speed)
        elif maxdepth == 0:
            heap_sort(arr[start:end+1], visualize, speed)
        else:
            pivot = partition(start, end)
            _introsort(start, pivot-1, maxdepth-1)
            _introsort(pivot+1, end, maxdepth-1)

    def partition(low, high):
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
        return i+1

    maxdepth = int(2 * math.log2(len(arr))) if len(arr) > 0 else 0
    _introsort(0, len(arr)-1, maxdepth)
    return arr

# ------------------ TimSort ------------------
def timsort(arr, visualize=None, speed=50):
    RUN = 32
    n = len(arr)
    for i in range(0, n, RUN):
        insertion_sort(arr[i:min(i+RUN, n)], visualize, speed)
    size = RUN
    while size < n:
        for left in range(0, n, 2*size):
            mid = min(n-1, left+size-1)
            right = min((left+2*size-1), n-1)
            merged = merge_sort(arr[left:right+1], visualize, speed)
            arr[left:left+len(merged)] = merged
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        size *= 2
    return arr

# ------------------ Bottom-Up Merge Sort ------------------
def bottom_up_merge_sort(arr, visualize=None, speed=50):
    n = len(arr)
    size = 1
    while size < n:
        for left in range(0, n, 2*size):
            mid = min(n, left+size)
            right = min(n, left+2*size)
            merged = merge_sort(arr[left:right], visualize, speed)
            arr[left:left+len(merged)] = merged
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        size *= 2
    return arr

# ------------------ Natural Merge Sort ------------------
def natural_merge_sort(arr, visualize=None, speed=50):
    def get_runs(a):
        runs = []
        n = len(a)
        i = 0
        while i < n:
            run = [a[i]]
            i += 1
            while i < n and a[i-1] <= a[i]:
                run.append(a[i])
                i += 1
            runs.append(run)
        return runs

    runs = get_runs(arr)
    while len(runs) > 1:
        new_runs = []
        for i in range(0, len(runs), 2):
            if i+1 < len(runs):
                merged = merge_sort(runs[i] + runs[i+1], visualize, speed)
                new_runs.append(merged)
            else:
                new_runs.append(runs[i])
        runs = new_runs
        arr = [v for run in runs for v in run]
        if visualize: visualize(arr)
        time.sleep(speed / 1000)
    return arr

# ------------------ Block Merge Sort ------------------
def block_merge_sort(arr, visualize=None, speed=50):
    n = len(arr)
    block_size = int(n**0.5)
    for start in range(0, n, block_size):
        end = min(n, start + block_size)
        arr[start:end] = insertion_sort(arr[start:end], visualize, speed)
    size = block_size
    while size < n:
        for start in range(0, n, 2*size):
            mid = min(n, start+size)
            end = min(n, start+2*size)
            merged = merge_sort(arr[start:end], visualize, speed)
            arr[start:start+len(merged)] = merged
            if visualize: visualize(arr)
            time.sleep(speed / 1000)
        size *= 2
    return arr