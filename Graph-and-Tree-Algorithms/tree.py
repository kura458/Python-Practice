
# ==========================================
# TREE ALGORITHMS TOOLKIT
# ==========================================


# Binary Tree Node
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# 1. Insert into Binary Search Tree
def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)

    elif value > root.value:
        root.right = insert(root.right, value)

    return root


# Build a Binary Search Tree
def build_bst(values):
    root = None

    for value in values:
        root = insert(root, value)

    return root


# 2. Search in Binary Search Tree
def search(root, value):
    if root is None:
        return False

    if root.value == value:
        return True

    if value < root.value:
        return search(root.left, value)

    return search(root.right, value)


# 3. Find Minimum Value
def find_min(root):
    if root is None:
        return None

    while root.left is not None:
        root = root.left

    return root.value


# 4. Delete from Binary Search Tree
def delete(root, value):
    if root is None:
        return None

    if value < root.value:
        root.left = delete(root.left, value)

    elif value > root.value:
        root.right = delete(root.right, value)

    else:
        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        successor = root.right

        while successor.left is not None:
            successor = successor.left

        root.value = successor.value
        root.right = delete(root.right, successor.value)

    return root


# 5. Inorder Traversal
def inorder(root):
    if root is None:
        return []

    return (
        inorder(root.left)
        + [root.value]
        + inorder(root.right)
    )


# 6. Preorder Traversal
def preorder(root):
    if root is None:
        return []

    return (
        [root.value]
        + preorder(root.left)
        + preorder(root.right)
    )


# 7. Postorder Traversal
def postorder(root):
    if root is None:
        return []

    return (
        postorder(root.left)
        + postorder(root.right)
        + [root.value]
    )


# 8. Level-Order Traversal
def level_order(root):
    if root is None:
        return []

    result = []
    queue = [root]

    while queue:
        node = queue.pop(0)
        result.append(node.value)

        if node.left is not None:
            queue.append(node.left)

        if node.right is not None:
            queue.append(node.right)

    return result


# 9. Tree Height
def tree_height(root):
    if root is None:
        return 0

    left_height = tree_height(root.left)
    right_height = tree_height(root.right)

    return 1 + max(left_height, right_height)


# 10. Count Nodes
def count_nodes(root):
    if root is None:
        return 0

    return (
        1
        + count_nodes(root.left)
        + count_nodes(root.right)
    )
