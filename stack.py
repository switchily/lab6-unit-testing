class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def push(self, item):
        self._items.append(item)

    def _ensure_not_empty(self):
        if self.is_empty():
            raise IndexError("stack is empty")

    def pop(self):
        self._ensure_not_empty()
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        self._ensure_not_empty()
        return self._items[-1]
