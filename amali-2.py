class DNode:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.back = None


class CQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    # isert at rear
    def ins(self, x):
        new_node = DNode(x)

        # queue is empty
        if self.is_empty():
            self.front = new_node
            self.rear = new_node
            new_node.next = new_node
            new_node.back = new_node
            return

        # normal
        new_node.back = self.rear
        new_node.next = self.front
        self.rear.next = new_node
        self.front.back = new_node
        self.rear = new_node

    # delete from front
    def delete(self):
        if self.is_empty():
            print("Queue is empty")
            return

        value = self.front.data

        # Only one element
        if self.front == self.rear:
            self.front = None
            self.rear = None
            return value

        # normal
        self.front = self.front.next
        self.front.back = self.rear
        self.rear.next = self.front
        return value

    def show(self):
        if self.is_empty():
            print("queue empty")
            return

        c = self.front
        while True:
            print(c.data, end=" ")
            c = c.next
            if c == self.front:
                break
        print()
