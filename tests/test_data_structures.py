import unittest
from models import Customer, MenuItem, Order, Restaurant
from order_queue import OrderQueue
from stack import OrderHistoryStack
from restaurant import RestaurantOrderManager


def make_order(order_id, name=None):
    customer = Customer(order_id, name or f"Customer {order_id}")
    return Order(order_id, customer, [MenuItem(1, "Burger", 8.99)])


class TestQueue(unittest.TestCase):
    def test_fifo(self):
        queue = OrderQueue()
        first, second = make_order(1), make_order(2)
        queue.enqueue(first)
        queue.enqueue(second)
        self.assertIs(queue.dequeue(), first)
        self.assertIs(queue.dequeue(), second)

    def test_to_list_does_not_remove_items(self):
        queue = OrderQueue()
        first, second = make_order(1), make_order(2)
        queue.enqueue(first)
        queue.enqueue(second)
        self.assertEqual([o.order_id for o in queue.to_list()], [1, 2])
        self.assertEqual(queue.size(), 2)

    def test_empty_dequeue_raises(self):
        with self.assertRaises(IndexError):
            OrderQueue().dequeue()


class TestStack(unittest.TestCase):
    def test_lifo(self):
        stack = OrderHistoryStack()
        first, second = make_order(1), make_order(2)
        stack.push(first)
        stack.push(second)
        self.assertIs(stack.pop(), second)
        self.assertIs(stack.pop(), first)

    def test_to_list_is_latest_first(self):
        stack = OrderHistoryStack()
        for order_id in (1, 2, 3):
            stack.push(make_order(order_id))
        self.assertEqual([o.order_id for o in stack.to_list()], [3, 2, 1])
        self.assertEqual(stack.size(), 3)

    def test_empty_pop_raises(self):
        with self.assertRaises(IndexError):
            OrderHistoryStack().pop()


class TestOrderManager(unittest.TestCase):
    def test_process_order_uses_queue_and_stack(self):
        restaurant = Restaurant("Test")
        manager = RestaurantOrderManager(restaurant)
        order = make_order(1)
        manager.submit_order(order)
        self.assertIs(manager.process_next_order(), order)
        self.assertEqual(order.status, "Completed")
        self.assertEqual(manager.order_queue.size(), 0)
        self.assertEqual(manager.order_history.size(), 1)

    def test_undo_moves_last_completed_order_back_to_queue(self):
        restaurant = Restaurant("Test")
        manager = RestaurantOrderManager(restaurant)
        order = make_order(1)
        manager.submit_order(order)
        manager.process_next_order()
        restored = manager.undo_last_processed_order()
        self.assertIs(restored, order)
        self.assertEqual(order.status, "Pending")
        self.assertEqual(manager.order_queue.peek(), order)

    def test_search_by_order_id(self):
        restaurant = Restaurant("Test")
        manager = RestaurantOrderManager(restaurant)
        for order_id in (101, 202, 303):
            manager.submit_order(make_order(order_id))
        self.assertEqual([o.order_id for o in manager.search_orders("202")], [202])

    def test_search_by_customer_name_is_case_insensitive(self):
        restaurant = Restaurant("Test")
        manager = RestaurantOrderManager(restaurant)
        manager.submit_order(make_order(101, "Alex Smith"))
        manager.submit_order(make_order(202, "Jordan Brown"))
        self.assertEqual([o.order_id for o in manager.search_orders("jordan")], [202])

    def test_insertion_sort(self):
        restaurant = Restaurant("Test")
        manager = RestaurantOrderManager(restaurant)
        for order_id in (30, 10, 20):
            manager.submit_order(make_order(order_id))
        self.assertEqual([o.order_id for o in manager.sort_orders_by_id()], [10, 20, 30])


if __name__ == "__main__":
    unittest.main()
