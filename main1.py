from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass
class Node:
    """Вузол однозв'язного списку."""
    data: int
    next: Optional["Node"] = None


class LinkedList:
    """Однозв'язний список."""

    def __init__(self, values: Iterable[int] = ()) -> None:
        self.head: Optional[Node] = None

        for value in values:
            self.append(value)

    def append(self, data: int) -> None:
        """Додавання нового елемента в кінець списку."""
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def to_list(self) -> list[int]:
        """Перетворення однозв'язного списку у звичайний список Python."""
        result: list[int] = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result

    def print_list(self) -> None:
        """Виведення списку на екран."""
        if self.head is None:
            print("Список порожній")
        else:
            print(" -> ".join(map(str, self.to_list())))

    def reverse(self) -> None:
        """
        Реверсування однозв'язного списку.
        Посилання між вузлами змінюються без створення нового списку.
        """
        previous: Optional[Node] = None
        current = self.head

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous

    def sort_merge(self) -> None:
        """Сортування списку методом злиття."""
        self.head = merge_sort(self.head)

    def sort_insertion(self) -> None:
        """Сортування списку методом вставок."""
        self.head = insertion_sort(self.head)


def split_list(head: Node) -> tuple[Optional[Node], Optional[Node]]:
    """
    Поділ списку на дві частини
    за допомогою повільного та швидкого вказівників.
    """
    slow = head
    fast = head.next

    while fast is not None and fast.next is not None:
        assert slow.next is not None
        slow = slow.next
        fast = fast.next.next

    second_half = slow.next
    slow.next = None

    return head, second_half


def merge_sorted_nodes(
    first: Optional[Node],
    second: Optional[Node]
) -> Optional[Node]:
    """
    Об'єднання двох відсортованих ланцюжків вузлів
    в один відсортований ланцюжок.
    """
    dummy = Node(0)
    tail = dummy

    while first is not None and second is not None:
        if first.data <= second.data:
            tail.next = first
            first = first.next
        else:
            tail.next = second
            second = second.next

        tail = tail.next

    if first is not None:
        tail.next = first
    else:
        tail.next = second

    return dummy.next


def merge_sort(head: Optional[Node]) -> Optional[Node]:
    """
    Сортування однозв'язного списку методом злиття.
    Складність: O(n log n).
    """
    if head is None or head.next is None:
        return head

    first_half, second_half = split_list(head)

    first_half = merge_sort(first_half)
    second_half = merge_sort(second_half)

    return merge_sorted_nodes(first_half, second_half)


def insertion_sort(head: Optional[Node]) -> Optional[Node]:
    """
    Сортування однозв'язного списку методом вставок.
    Складність: O(n²).
    """
    sorted_head: Optional[Node] = None
    current = head

    while current is not None:
        next_node = current.next

        if sorted_head is None or current.data < sorted_head.data:
            current.next = sorted_head
            sorted_head = current
        else:
            position = sorted_head

            while (
                position.next is not None
                and position.next.data <= current.data
            ):
                position = position.next

            current.next = position.next
            position.next = current

        current = next_node

    return sorted_head


def merge_sorted_lists(
    first_list: LinkedList,
    second_list: LinkedList
) -> LinkedList:
    """
    Об'єднання двох відсортованих однозв'язних списків
    в один відсортований список.
    """
    merged_list = LinkedList()

    merged_list.head = merge_sorted_nodes(
        first_list.head,
        second_list.head
    )

    return merged_list


def main() -> None:
    """Перевірка роботи всіх функцій."""

    print("1. РЕВЕРСУВАННЯ ОДНОЗВ'ЯЗНОГО СПИСКУ")
    linked_list = LinkedList([5, 3, 8, 1, 4])

    print("Початковий список:")
    linked_list.print_list()

    linked_list.reverse()

    print("Список після реверсування:")
    linked_list.print_list()

    print("\n2. СОРТУВАННЯ СПИСКУ МЕТОДОМ ЗЛИТТЯ")
    merge_list = LinkedList([7, 2, 9, 1, 5, 3])

    print("Список до сортування:")
    merge_list.print_list()

    merge_list.sort_merge()

    print("Список після сортування:")
    merge_list.print_list()

    print("\n3. СОРТУВАННЯ СПИСКУ МЕТОДОМ ВСТАВОК")
    insertion_list = LinkedList([10, 4, 6, 2, 8, 1])

    print("Список до сортування:")
    insertion_list.print_list()

    insertion_list.sort_insertion()

    print("Список після сортування:")
    insertion_list.print_list()

    print("\n4. ОБ'ЄДНАННЯ ДВОХ ВІДСОРТОВАНИХ СПИСКІВ")
    first_list = LinkedList([1, 4, 7, 10])
    second_list = LinkedList([2, 3, 6, 8, 12])

    print("Перший відсортований список:")
    first_list.print_list()

    print("Другий відсортований список:")
    second_list.print_list()

    merged_list = merge_sorted_lists(first_list, second_list)

    print("Об'єднаний відсортований список:")
    merged_list.print_list()


if __name__ == "__main__":
    main()