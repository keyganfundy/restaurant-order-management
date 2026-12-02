from models import Order
from order_queue import OrderQueue
from stack import OrderHistoryStack


class RestaurantOrderManager:
    """Coordinates restaurant orders using the custom Queue and Stack."""

    def __init__(self, restaurant):
        self.restaurant = restaurant
        self.order_queue = OrderQueue()
        self.order_history = OrderHistoryStack()

    def submit_order(self, order: Order):
        self.restaurant.add_order(order)
        self.order_queue.enqueue(order)

    def process_next_order(self):
        order = self.order_queue.dequeue()
        order.set_status("Completed")
        self.order_history.push(order)
        return order

    def undo_last_processed_order(self):
        if self.order_history.is_empty():
            raise IndexError("There are no processed orders to undo.")
        order = self.order_history.pop()
        order.set_status("Pending")
        self.order_queue.enqueue(order)
        return order

    def delete_pending_order(self, order_id):
        """Delete a pending order from the Queue and restaurant records."""
        order = self.order_queue.remove_by_order_id(order_id)
        self.restaurant.orders = [
            existing for existing in self.restaurant.orders
            if existing.order_id != order_id
        ]
        return order

    def delete_completed_order(self, order_id):
        """Delete a completed order from the history stack and restaurant records."""
        order = self.order_history.remove_by_order_id(order_id)
        self.restaurant.orders = [
            existing for existing in self.restaurant.orders
            if existing.order_id != order_id
        ]
        return order

    def move_pending_order(self, order_id, direction):
        """Move a pending order one position toward the front or rear."""
        order = self.restaurant.find_order(order_id)
        if order is None or order.status != "Pending":
            raise ValueError(f"Order #{order_id} is not pending in the queue.")
        return self.order_queue.move_by_order_id(order_id, direction)

    def search_orders(self, search_term):
        """Case-insensitive search by order ID or customer name."""
        term = str(search_term).strip().lower()
        if not term:
            return []
        return [
            order for order in self.restaurant.orders
            if term in str(order.order_id).lower()
            or term in order.customer.name.lower()
        ]

    @staticmethod
    def _insertion_sort_orders(orders):
        """Return a new list sorted by order ID using insertion sort."""
        sorted_orders = orders.copy()
        for i in range(1, len(sorted_orders)):
            key = sorted_orders[i]
            j = i - 1
            while j >= 0 and sorted_orders[j].order_id > key.order_id:
                sorted_orders[j + 1] = sorted_orders[j]
                j -= 1
            sorted_orders[j + 1] = key
        return sorted_orders

    def sort_orders_by_id(self, orders=None):
        """Programmer-written insertion sort; returns a new sorted list."""
        source = self.restaurant.orders if orders is None else orders
        return self._insertion_sort_orders(source)

    def sort_pending_orders_by_id(self):
        """Sort the pending queue in place with insertion sort."""
        sorted_orders = self.sort_orders_by_id(self.pending_orders())
        self.order_queue.replace(sorted_orders)
        return sorted_orders

    def pending_orders(self):
        return self.order_queue.to_list()

    def completed_orders(self):
        return self.order_history.to_list()
