from node import Node


class Stack:

    def __init__(self):
        # STACK (LIFO): Linked-list implementation — top pointer tracks most recent insertion
        self._top = None
        self._size = 0

    def push(self, item):
        # STACK: New node becomes top — O(1) insertion at head of linked list
        new_node = Node(item)
        new_node.next = self._top
        self._top = new_node
        self._size += 1

    def pop(self):
        # STACK: Remove and return top node — O(1) LIFO extraction
        if self.is_empty():
            return None
        data = self._top.data
        self._top = self._top.next
        self._size -= 1
        return data

    def peek(self):
        # STACK: Read top without removal — O(1)
        if self.is_empty():
            return None
        return self._top.data

    def is_empty(self):
        return self._top is None

    def size(self):
        return self._size

    def to_list(self):
        # STACK: Traverse linked list top→bottom, yielding LIFO-ordered view
        result = []
        current = self._top
        while current:
            result.append(current.data)
            current = current.next
        return result

    def clear(self):
        # STACK: Discard all nodes by resetting head pointer
        self._top = None
        self._size = 0
