from node import Node


class DispatchQueue:

    def __init__(self):
        # QUEUE (FIFO): Linked-list implementation — front/rear pointers for O(1) operations
        self._front = None
        self._rear = None
        self._size = 0

    def enqueue(self, item):
        # QUEUE: Append to rear — O(1) — preserves arrival order
        new_node = Node(item)
        if self._rear:
            self._rear.next = new_node
        self._rear = new_node
        if self._front is None:
            self._front = new_node
        self._size += 1

    def dequeue(self):
        # QUEUE: Remove from front — O(1) — earliest enqueued item exits first (FIFO)
        if self.is_empty():
            return None
        data = self._front.data
        self._front = self._front.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return data

    def front_item(self):
        # QUEUE: Inspect front element without removal
        if self.is_empty():
            return None
        return self._front.data

    def is_empty(self):
        return self._front is None

    def size(self):
        return self._size

    def to_list(self):
        # QUEUE: Traverse front→rear returning FIFO-ordered snapshot
        result = []
        current = self._front
        while current:
            result.append(current.data)
            current = current.next
        return result
