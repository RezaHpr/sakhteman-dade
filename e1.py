class Node:
    def __init__(self, x):
        self.data = x
        self.next = None
        self.back = None


class TwoWayLinkedList:
    def __init__(self):
        self.head = None

    def ins_first(self, x):
        if self.head is None:
            self.head = Node(x)
            return
        a = Node(x)
        a.next = self.head
        self.head = a
        a.next.back = a

    def ins_last(self, x):
        if self.head is None:
            self.ins_first(x)
            return
        c = self.head
        while c.next:
            c = c.next
        a = Node(x)
        c.next = a
        a.back = c


def merge_all(main_two_way_list: TwoWayLinkedList, lists):
    main = TwoWayLinkedList()
    for linked_list in lists:
        current = linked_list.head

        while current.data:
            # تشخیص حلقوی بودن لیست
            # اگر حلقوی بود آنرا ساده میکنیم که وقتی به عضو آخر رسیدیم کد متوجه شود
            if current.next == linked_list.head:
                # شکستن حلقه لیست حلقوی
                current.next = None

            main.ins_last(current.data)

            if current.next:
                current = current.next
            else:
                break
