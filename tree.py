def count_leaves(root):
    if root is None:
        return 0
    if root.left_child is None and root.right_child is None:
        return 1
    return count_leaves(root.left_child) + count_leaves(root.right_child)


def count_one_deg(root):
    if root is None:
        return 0
    if root.left_child is None and root.right_child:
        return 1 + count_one_deg(root.right_child)
    if root.right_child is None and root.left_chid:
        return 1 + count_one_deg(root.left_child)
    return count_one_deg(root.left_child) + count_one_deg(root.right_child)


def count_two_deg(root):
    if root is None:
        return 0
    if root.right_child is None and root.left_chid:
        return 1 + count_two_deg(root.left_child)
    if root.left_child is None and root.right_child:
        return 1 + count_two_deg(root.right_child)
    return count_two_deg(root.left_child) + count_two_deg(root.right_child) + 1


def sum_tree(root):
    if root is None:
        return 0
    if root.right_child is None and root.left_child:
        return sum_tree(root.left_child) + root.Data
    if root.left_child is None and root.right_child:
        return sum_tree(root.right_child) + root.Data
    return sum_tree(root.left_child) + sum_tree(root.right_child) + root.Data


def count_node(root):
    if root is None:
        return 0
    return count_node(root.left_child) + count_node(root.right_child) + 1


def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left_child) + height(root.right_child))


def pre(root):
    if root is None:
        return
    print(root.Data)
    pre(root.right_child)
    pre(root.left_child)


def inorder(root):
    if root is None:
        return
    inorder(root.left_child)
    print(root.Data)
    inorder(root.right_child)


def postorder(root):
    if root is None:
        return
    print(root.Data)
    postorder(root.left_child)
    postorder(root.right_child)


def search(root, t):
    if root is None:
        return False
    if root.Data == t:
        return True
    return search(root.left_child) or search(root.right_child)


def max_t(root):
    if root is None:
        return float("-Inf")
    return max(max_t(root.right_child), max_t(root.left_child), root.Data)
