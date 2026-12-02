class _StackNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class OrderHistoryStack:
    """LIFO stack implemented with linked nodes."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, order):
        node = _StackNode(order)
        node.next = self._top
        self._top = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack.")
        order = self._top.value
        self._top = self._top.next
        self._size -= 1
        return order

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack.")
        return self._top.value

    def to_list(self):
        """Return history from most recent to oldest without removing it."""
        values = []
        current = self._top
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def remove_by_order_id(self, order_id):
        """Remove a matching order from anywhere in the stack while preserving order."""
        previous = None
        current = self._top

        while current is not None:
            if current.value.order_id == order_id:
                if previous is None:
                    self._top = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return current.value

            previous = current
            current = current.next

        raise ValueError(f"Order #{order_id} was not found in the history stack.")

    def is_empty(self):
        return self._top is None

    def size(self):
        return self._size

    def __len__(self):
        return self._size
