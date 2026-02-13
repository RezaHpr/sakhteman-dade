class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left:
                self._insert(node.left, value)
            else:
                node.left = Node(value)
        else:
            if node.right:
                self._insert(node.right, value)
            else:
                node.right = Node(value)

    def find_path(self, start_value, end_value):
        start_node = self._find_node(self.root, start_value)
        end_node = self._find_node(self.root, end_value)

        if not start_node or not end_node:
            print("not found")
            return

        start_path = self._find_path(self.root, start_value)
        end_path = self._find_path(self.root, end_value)

        # پیدا کردن نقطه اشتراک مسیرها
        common_ancestor = None
        for s, e in zip(start_path, end_path):
            if s == e:
                common_ancestor = s
            else:
                break

        start_to_common_ancestor = []
        for node in start_path[: start_path.index(common_ancestor) + 1]:
            start_to_common_ancestor(node.value)

        common_ancestor_to_end = []
        for node in end_path[end_path.index(common_ancestor) :]:
            common_ancestor_to_end.append(node.value)

        full_path = start_to_common_ancestor + common_ancestor_to_end[::-1][1:]
        print(full_path)

    def _find_node(self, node, value):
        if not node:
            return None
        if value == node.value:
            return node
        elif value < node.value:
            return self._find_node(node.left, value)
        else:
            return self._find_node(node.right, value)

    def _find_path(self, node, value):
        path = []
        while node:
            path.append(node)
            if value == node.value:
                break
            elif value < node.value:
                node = node.left
            else:
                node = node.right
        return path


def add_student_number_to_tree(bst, student_number):
    student_number_str = str(student_number)

    for digit in student_number_str:
        bst.insert(int(digit))

    start_value = int(student_number_str[0])
    end_value = int(student_number_str[-1])

    bst.find_path(start_value, end_value)


bst = BinarySearchTree()

student_number = 40216341054567

add_student_number_to_tree(bst, student_number)
