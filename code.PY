"""
AVL Tree insertion
Builds the tree from 40,30,50,20,60,35,45,46,41,70 and then inserts 44.
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1   # a new node is a leaf


def height(node):
    return node.height if node else 0


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))


def balance_factor(node):
    # left height minus right height*/
    return height(node.left) - height(node.right) if node else 0


def rotate_right(y):
    """
          y                x
         / \\              / \\
        x   C    -->     A   y
       / \\                  / \\
      A   B                B   C
    """
    x = y.left
    b = x.right

    x.right = y
    y.left = b

    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    """
        x                    y
       / \\                  / \\
      A   y      -->       x   C
         / \\              / \\
        B   C            A   B
    """
    y = x.right
    b = y.left

    y.left = x
    x.right = b

    update_height(x)
    update_height(y)
    return y


def insert(node, key, log=None):
    # 1. Normal BST insertion
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key, log)
    elif key > node.key:
        node.right = insert(node.right, key, log)
    else:
        return node  # duplicates are not allowed

    # 2. Update height of this ancestor
    update_height(node)

    # 3. Check balance
    bf = balance_factor(node)

    # Left-Left
    if bf > 1 and key < node.left.key:
        if log is not None:
            log.append(f"Node {node.key} unbalanced (bf={bf}): LL case -> right rotate at {node.key}")
        return rotate_right(node)

    # Right-Right
    if bf < -1 and key > node.right.key:
        if log is not None:
            log.append(f"Node {node.key} unbalanced (bf={bf}): RR case -> left rotate at {node.key}")
        return rotate_left(node)

    # Left-Right
    if bf > 1 and key > node.left.key:
        if log is not None:
            log.append(f"Node {node.key} unbalanced (bf={bf}): LR case -> left rotate at {node.left.key}, "
                       f"then right rotate at {node.key}")
        node.left = rotate_left(node.left)
        return rotate_right(node)

    # Right-Left
    if bf < -1 and key < node.right.key:
        if log is not None:
            log.append(f"Node {node.key} unbalanced (bf={bf}): RL case -> right rotate at {node.right.key}, "
                       f"then left rotate at {node.key}")
        node.right = rotate_right(node.right)
        return rotate_left(node)

    return node


def print_tree(node, prefix="", is_left=True, is_root=True):
    """Sideways-friendly text drawing: each line shows key (height, balance factor)."""
    if node is None:
        return
    label = f"{node.key}  (h={node.height}, bf={balance_factor(node)})"
    if is_root:
        print(label)
        child_prefix = ""
    else:
        print(prefix + ("L-- " if is_left else "R-- ") + label)
        child_prefix = prefix + ("|   " if is_left else "    ")
    # print right first so the output reads like a tree turned on its side
    children = [(node.left, True), (node.right, False)]
    children = [(c, side) for c, side in children if c is not None]
    for child, side in children:
        print_tree(child, child_prefix, side, False)


def inorder(node):
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []


def preorder(node):
    return [node.key] + preorder(node.left) + preorder(node.right) if node else []


if __name__ == "__main__":
    elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]

    root = None
    for k in elements:
        root = insert(root, k)

    print("AVL tree before inserting 44")
    print("-" * 40)
    print_tree(root)
    print("Preorder :", preorder(root))
    print()

    log = []
    root = insert(root, 44, log)

    print("Inserting 44")
    print("-" * 40)
    for line in log:
        print(line)
    print()

    print("AVL tree after inserting 44")
    print("-" * 40)
    print_tree(root)
    print("Inorder  :", inorder(root))
    print("Preorder :", preorder(root))