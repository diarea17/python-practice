"""Самостійна робота № 14: базові структури даних — односпрямований зв'язний список (Node, LinkedList)."""


class Node:
    """Вузол списку: значення та посилання на наступний вузол."""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Односпрямований зв'язний список."""

    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, value):
        """Додає елемент у кінець списку. O(N)."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    def prepend(self, value):
        """Додає елемент на початок списку. O(1)."""
        new_node = Node(value)
        new_node.next = self.head      # новий вузол вказує на колишню голову
        self.head = new_node           # голова тепер — новий вузол
        self.size += 1

    def pop_first(self):
        """Видаляє перший елемент і повертає його значення. O(1)."""
        if self.head is None:
            raise IndexError("pop_first з порожнього списку")
        value = self.head.value
        self.head = self.head.next     # голова зсувається на другий вузол
        self.size -= 1
        return value

    def pop(self):
        """Видаляє останній елемент і повертає його значення. O(N)."""
        if self.head is None:
            raise IndexError("pop з порожнього списку")
        if self.head.next is None:     # в списку один елемент
            value = self.head.value
            self.head = None
            self.size -= 1
            return value
        current = self.head
        while current.next.next is not None:   # зупиняємось на передостанньому вузлі
            current = current.next
        value = current.next.value
        current.next = None
        self.size -= 1
        return value

    def __len__(self):
        return self.size

    def __str__(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        parts.append("None")
        return "Linked List: " + " -> ".join(parts)


def main():
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(30)
    linked_list.pop()
    linked_list.append(40)
    print(linked_list)
    assert str(linked_list) == "Linked List: 5 -> 20 -> 40 -> None"

    # Граничні випадки
    empty = LinkedList()
    assert str(empty) == "Linked List: None"
    empty.prepend(1)
    assert str(empty) == "Linked List: 1 -> None"
    assert empty.pop_first() == 1
    assert len(empty) == 0 and empty.head is None

    single = LinkedList()
    single.append(7)
    assert single.pop() == 7
    assert single.head is None

    for method in (empty.pop_first, empty.pop):
        try:
            method()
        except IndexError as error:
            print(f"IndexError: {error}")

    # Повернені значення та довжина
    data = LinkedList()
    for x in (1, 2, 3):
        data.append(x)
    data.prepend(0)
    assert len(data) == 4
    assert data.pop_first() == 0
    assert data.pop() == 3
    assert str(data) == "Linked List: 1 -> 2 -> None"
    print("Усі перевірки пройдено: OK")


if __name__ == "__main__":
    main()
