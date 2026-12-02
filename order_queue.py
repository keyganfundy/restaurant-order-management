class _QueueNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class OrderQueue:
    """FIFO queue implemented with linked nodes."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def enqueue(self, order):
        node = _QueueNode(order)
        if self._rear is None:
            self._front = self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue.")
        order = self._front.value
        self._front = self._front.next
        self._size -= 1
        if self._front is None:
            self._rear = None
        return order

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue.")
        return self._front.value

    def to_list(self):
        """Return queue contents from front to rear without removing them."""
        values = []
        current = self._front
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def remove_by_order_id(self, order_id):
        """Remove a matching pending order from anywhere in the queue.

        The relative FIFO order of all remaining orders is preserved.
        """
        previous = None
        current = self._front

        while current is not None:
            if current.value.order_id == order_id:
                if previous is None:
                    self._front = current.next
                else:
                    previous.next = current.next

                if current is self._rear:
                    self._rear = previous

                self._size -= 1
                if self._front is None:
                    self._rear = None
                return current.value

            previous = current
            current = current.next

        raise ValueError(f"Order #{order_id} was not found in the pending queue.")

    def move_by_order_id(self, order_id, direction):
        """Move an order one position toward the front or rear of the queue.

        ``direction`` must be ``-1`` to move toward the front (earlier
        processing) or ``1`` to move toward the rear (later processing).
        Returns ``True`` when the order moved and ``False`` when it was
        already at the requested boundary.
        """
        if direction not in (-1, 1):
            raise ValueError("Queue movement direction must be -1 or 1.")

        previous_previous = None
        previous = None
        current = self._front

        while current is not None and current.value.order_id != order_id:
            previous_previous = previous
            previous = current
            current = current.next

        if current is None:
            raise ValueError(f"Order #{order_id} was not found in the pending queue.")

        if direction == -1:
            if previous is None:
                return False

            previous.next = current.next
            current.next = previous
            if previous_previous is None:
                self._front = current
            else:
                previous_previous.next = current
            if current is self._rear:
                self._rear = previous
            return True

        next_node = current.next
        if next_node is None:
            return False

        current.next = next_node.next
        next_node.next = current
        if previous is None:
            self._front = next_node
        else:
            previous.next = next_node
        if current is self._rear:
            self._rear = next_node
        return True

    def replace(self, values):
        """Replace the queue contents with ``values`` in the given order."""
        self._front = None
        self._rear = None
        self._size = 0
        for value in values:
            self.enqueue(value)

    def is_empty(self):
        return self._front is None

    def size(self):
        return self._size

    def __len__(self):
        return self._size
