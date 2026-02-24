# utils.py

class Metrics:
    """
    Tracks comparisons and swaps for visualization and educational purposes.
    """
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0

    def reset(self):
        self.comparisons = 0
        self.swaps = 0

    def compare(self):
        self.comparisons += 1

    def swap(self):
        self.swaps += 1

    def get(self):
        return {'comparisons': self.comparisons, 'swaps': self.swaps}


# ------------------ Array Helpers ------------------
def generate_array(size=20, pattern='random'):
    import random
    if pattern == 'random':
        return [random.randint(1, 100) for _ in range(size)]
    elif pattern == 'sorted':
        return list(range(1, size+1))
    elif pattern == 'reversed':
        return list(range(size, 0, -1))
    elif pattern == 'few_unique':
        values = [random.randint(1, size//3) for _ in range(size)]
        return values
    elif pattern == 'nearly_sorted':
        arr = list(range(1, size+1))
        for _ in range(size // 5):
            i, j = random.sample(range(size), 2)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    else:
        return [random.randint(1, 100) for _ in range(size)]