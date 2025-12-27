from dataclasses import dataclass
from typing import Optional, Iterable, List


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class LinkedList:
    def __init__(self, values: Optional[Iterable[int]] = None):
        self.head: Optional[Node] = None
        if values is not None:
            for v in values:
                self.append(v)

    def append(self, value: int) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def to_list(self) -> List[int]:
        result: List[int] = []
        cur = self.head
        while cur is not None:
            result.append(cur.value)
            cur = cur.next
        return result

    # 1) Реверсування: змінюємо посилання між вузлами
    def reverse(self) -> None:
        prev: Optional[Node] = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    # 2) Сортування: merge sort для однозв'язного списку
    def sort(self) -> None:
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head: Optional[Node]) -> Optional[Node]:
        if head is None or head.next is None:
            return head

        mid = self._split_middle(head)
        left = self._merge_sort(head)
        right = self._merge_sort(mid)
        return merge_sorted_heads(left, right)

    def _split_middle(self, head: Node) -> Optional[Node]:
        slow: Node = head
        fast: Optional[Node] = head.next

        while fast is not None and fast.next is not None:
            slow = slow.next  # type: ignore[assignment]
            fast = fast.next.next

        mid = slow.next
        slow.next = None
        return mid


# 3) Об'єднання двох відсортованих списків (працює з "головами" списків)
def merge_sorted_heads(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = Node(0)
    tail = dummy

    while a is not None and b is not None:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a if a is not None else b
    return dummy.next


def merge_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    merged = LinkedList()
    merged.head = merge_sorted_heads(list1.head, list2.head)
    return merged


if __name__ == "__main__":
    ll = LinkedList([3, 1, 4, 2])
    print("Початковий список:", ll.to_list())

    ll.reverse()
    print("Після реверсу:", ll.to_list())

    ll.sort()
    print("Після сортування:", ll.to_list())

    a = LinkedList([1, 3, 5, 7])
    b = LinkedList([2, 4, 6, 8])
    merged = merge_sorted_lists(a, b)
    print("Злиття двох відсортованих:", merged.to_list())
