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

    def sort_orders_by_id(self):
        """Programmer-written insertion sort; returns a new sorted list."""
        sorted_orders = self.restaurant.orders.copy()
        for i in range(1, len(sorted_orders)):
            key = sorted_orders[i]
            j = i - 1
            while j >= 0 and sorted_orders[j].order_id > key.order_id:
                sorted_orders[j + 1] = sorted_orders[j]
                j -= 1
            sorted_orders[j + 1] = key
        return sorted_orders

    def pending_orders(self):
        return self.order_queue.to_list()

    def completed_orders(self):
        return self.order_history.to_list()
