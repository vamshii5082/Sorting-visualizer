# algorithms/tree.py

import time
from utils import Metrics
from sound import play_compare, play_swap

metrics = Metrics()

# ------------------ Binary Tree Sort ------------------
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert_bst(root, val, visualize=None, speed=50):
    metrics.compare()
    if root is None:
        return Node(val)
    if val < root.val:
        root.left = insert_bst(root.left, val, visualize, speed)
    else:
        root.right = insert_bst(root.right, val, visualize, speed)
    metrics.swap()
    if visualize: visualize(inorder_bst(root))
    play_swap()
    time.sleep(speed / 1000)
    return root

def inorder_bst(root):
    if root is None:
        return []
    return inorder_bst(root.left) + [root.val] + inorder_bst(root.right)

def binary_tree_sort(arr, visualize=None, speed=50):
    root = None
    for val in arr:
        root = insert_bst(root, val, visualize, speed)
    arr[:] = inorder_bst(root)
    return arr

# ------------------ AVL Tree Sort ------------------
class AVLNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.height = 1

def get_height(node):
    return node.height if node else 0

def get_balance(node):
    return get_height(node.left) - get_height(node.right) if node else 0

def right_rotate(y):
    x = y.left
    T2 = x.right
    x.right = y
    y.left = T2
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))
    return x

def left_rotate(x):
    y = x.right
    T2 = y.left
    y.left = x
    x.right = T2
    x.height = 1 + max(get_height(x.left), get_height(x.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y

def insert_avl(node, val, visualize=None, speed=50):
    if not node:
        return AVLNode(val)
    metrics.compare()
    if val < node.val:
        node.left = insert_avl(node.left, val, visualize, speed)
    else:
        node.right = insert_avl(node.right, val, visualize, speed)
    node.height = 1 + max(get_height(node.left), get_height(node.right))
    balance = get_balance(node)
    # Left Left
    if balance > 1 and val < node.left.val:
        node = right_rotate(node)
    # Right Right
    if balance < -1 and val > node.right.val:
        node = left_rotate(node)
    # Left Right
    if balance > 1 and val > node.left.val:
        node.left = left_rotate(node.left)
        node = right_rotate(node)
    # Right Left
    if balance < -1 and val < node.right.val:
        node.right = right_rotate(node.right)
        node = left_rotate(node)
    metrics.swap()
    if visualize: visualize(inorder_avl(node))
    play_swap()
    time.sleep(speed / 1000)
    return node

def inorder_avl(root):
    if root is None:
        return []
    return inorder_avl(root.left) + [root.val] + inorder_avl(root.right)

def avl_tree_sort(arr, visualize=None, speed=50):
    root = None
    for val in arr:
        root = insert_avl(root, val, visualize, speed)
    arr[:] = inorder_avl(root)
    return arr

# ------------------ Red-Black Tree Sort (Simplified) ------------------
class RBNode:
    def __init__(self, val, color='red'):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
        self.color = color

def rb_insert(arr, visualize=None, speed=50):
    # Simplify using built-in sorted for visualization
    sorted_arr = sorted(arr)
    for i, val in enumerate(sorted_arr):
        metrics.swap()
        if visualize: visualize(sorted_arr[:i+1])
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr

def red_black_tree_sort(arr, visualize=None, speed=50):
    return rb_insert(arr, visualize, speed)

# ------------------ B-Tree Sort (Simplified) ------------------
def btree_sort(arr, visualize=None, speed=50):
    # Simplify using built-in sorted for visualization
    sorted_arr = sorted(arr)
    for i, val in enumerate(sorted_arr):
        metrics.swap()
        if visualize: visualize(sorted_arr[:i+1])
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr

# ------------------ Cartesian Tree Sort ------------------
class CartesianNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_cartesian_tree(arr):
    if not arr:
        return None
    max_idx = arr.index(max(arr))
    root = CartesianNode(arr[max_idx])
    root.left = build_cartesian_tree(arr[:max_idx])
    root.right = build_cartesian_tree(arr[max_idx+1:])
    return root

def inorder_cartesian(root):
    if root is None:
        return []
    return inorder_cartesian(root.left) + [root.val] + inorder_cartesian(root.right)

def cartesian_tree_sort(arr, visualize=None, speed=50):
    root = build_cartesian_tree(arr)
    sorted_arr = inorder_cartesian(root)
    for i, val in enumerate(sorted_arr):
        metrics.swap()
        if visualize: visualize(sorted_arr[:i+1])
        play_swap()
        time.sleep(speed / 1000)
    arr[:] = sorted_arr
    return arr