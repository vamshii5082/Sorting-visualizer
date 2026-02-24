# algorithms/misc.py

import time
import random
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()
MAX_SAFE_SIZE = 10  # Limit extremely slow algorithms

# ------------------ Spaghetti Sort ------------------
def spaghetti_sort(arr, visualize=None, speed=50):
    n = len(arr)
    if n == 0: return arr
    max_val = max(arr)
    sorted_arr = []
    for level in range(max_val, 0, -1):
        for x in arr:
            metrics.compare()
            if x >= level:
                sorted_arr.append(x)
                metrics.swap()
                if visualize: visualize(sorted_arr)
                play_swap()
                time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr

# ------------------ Brick Sort (Odd-Even Sort) ------------------
def brick_sort(arr, visualize=None, speed=50):
    n = len(arr)
    is_sorted = False
    while not is_sorted:
        is_sorted = True
        # Odd phase
        for i in range(1, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                is_sorted = False
                if visualize: visualize(arr, [i, i+1])
                play_swap()
                time.sleep(speed / 1000)
        # Even phase
        for i in range(0, n-1, 2):
            metrics.compare()
            if arr[i] > arr[i+1]:
                arr[i], arr[i+1] = arr[i+1], arr[i]
                metrics.swap()
                is_sorted = False
                if visualize: visualize(arr, [i, i+1])
                play_swap()
                time.sleep(speed / 1000)
    return arr

# ------------------ Circle Sort ------------------
def circle_sort(arr, visualize=None, speed=50):
    from algorithms.niche import circle_sort as niche_circle_sort
    return niche_circle_sort(arr, visualize, speed)

# ------------------ Bead Sort (Gravity Sort) ------------------
def bead_sort(arr, visualize=None, speed=50):
    if len(arr) == 0:
        return arr
    max_val = max(arr)
    beads = [[0]*max_val for _ in range(len(arr))]
    for i, num in enumerate(arr):
        for j in range(num):
            beads[i][j] = 1
    for j in range(max_val):
        sum_ = 0
        for i in range(len(arr)):
            sum_ += beads[i][j]
            beads[i][j] = 0
        for i in range(len(arr)-sum_, len(arr)):
            beads[i][j] = 1
    for i in range(len(arr)):
        arr[i] = sum(beads[i])
        if visualize: visualize(arr)
        play_swap()
        time.sleep(speed / 1000)
    return arr

# ------------------ Postman Sort ------------------
def postman_sort(arr, visualize=None, speed=50):
    # Approximate using bucket sort
    from algorithms.linear import bucket_sort
    return bucket_sort(arr, visualize, speed)



# ------------------ Slow / Stooge / Shaker / Strand / Pancake / Cocktail Shaker ------------------
def slow_sort(arr, visualize=None, speed=50):
    from algorithms.niche import slow_sort
    return slow_sort(arr, visualize, speed)

def stooge_sort(arr, visualize=None, speed=50):
    from algorithms.niche import stooge_sort
    return stooge_sort(arr, visualize, speed)

def shaker_sort(arr, visualize=None, speed=50):
    from algorithms.niche import cocktail_shaker_sort
    return shaker_sort(arr, visualize, speed)

def strand_sort(arr, visualize=None, speed=50):
    from algorithms.niche import strand_sort
    return strand_sort(arr, visualize, speed)

def pancake_sort(arr, visualize=None, speed=50):
    from algorithms.niche import pancake_sort
    return pancake_sort(arr, visualize, speed)

def cocktail_shaker_sort(arr, visualize=None, speed=50):
    from algorithms.niche import cocktail_shaker_sort
    return cocktail_shaker_sort(arr, visualize, speed)